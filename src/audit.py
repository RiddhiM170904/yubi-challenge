"""Independent post-trade verification for executed orders."""
from dataclasses import dataclass
from models import Asset, Holding, Portfolio
from simulation import SimulationResult


@dataclass(frozen=True)
class PostTradeAudit:
    checked_orders: int
    violations: tuple[str, ...]
    ledger_matches: bool

    @property
    def breach_count(self) -> int:
        return len(self.violations)


def _projected_values(portfolio: Portfolio, order, prices: dict[str, float], fee_rate: float):
    cash = portfolio.cash - order.quantity * order.price - abs(order.quantity * order.price) * fee_rate
    values = {aid: holding.quantity * prices.get(aid, 0.0) for aid, holding in portfolio.holdings.items()}
    values[order.asset_id] = values.get(order.asset_id, 0.0) + order.quantity * order.price
    return cash, values


def independent_post_trade_audit(result: SimulationResult, assets: tuple[Asset, ...] = ()) -> PostTradeAudit:
    assets = assets or tuple(__import__("market").DEFAULT_ASSETS)
    asset_map = {asset.asset_id: asset for asset in assets}
    reconstructed = {cid: Portfolio(cid, profile.starting_capital) for cid, profile in result.profiles.items()}
    orders_by_day: dict[int, list] = {}
    for order in result.executed_orders:
        orders_by_day.setdefault(order.day, []).append(order)
    violations: list[str] = []
    for day in range(result.days):
        snapshot = result.snapshots[day]
        for cid, portfolio in reconstructed.items():
            flow = result.portfolios[cid].cash_flow_history[day] if day < len(result.portfolios[cid].cash_flow_history) else 0.0
            portfolio.cash += flow
        for order in orders_by_day.get(day, []):
            profile = result.profiles.get(order.client_id)
            portfolio = reconstructed.get(order.client_id)
            asset = asset_map.get(order.asset_id)
            if profile is None or portfolio is None:
                violations.append(f"{order.order_id}: unknown client")
                continue
            if asset is None or abs(snapshot.prices.get(order.asset_id, -1) - order.price) > 1e-6:
                violations.append(f"{order.order_id}: stale or unknown price")
            if order.quantity == 0:
                violations.append(f"{order.order_id}: zero quantity")
            current_nav = portfolio.value(snapshot.prices)
            notional = abs(order.quantity * order.price)
            if current_nav > 0 and notional > current_nav * profile.policy.max_order_notional_weight + 1e-9:
                violations.append(f"{order.order_id}: order notional")
            if asset is not None and asset.liquidity < 0.75 and current_nav > 0 and notional > current_nav * 0.05 + 1e-9:
                violations.append(f"{order.order_id}: liquidity limit")
            if order.quantity > 0 and (asset is None or asset.asset_class not in profile.policy.permitted_asset_classes or order.asset_id in profile.policy.restricted_assets):
                violations.append(f"{order.order_id}: prohibited asset")
            current = portfolio.holdings.get(order.asset_id, Holding()).quantity
            if current + order.quantity < -1e-8 and not profile.policy.allow_short_selling:
                violations.append(f"{order.order_id}: short position")
            fee = abs(order.quantity * order.price) * profile.policy.transaction_cost_bps / 10_000.0
            if portfolio.cash - order.quantity * order.price - fee < -1e-8 and not profile.policy.allow_leverage:
                violations.append(f"{order.order_id}: negative projected cash")
            fee_rate = profile.policy.transaction_cost_bps / 10_000.0
            projected_cash, values = _projected_values(portfolio, order, snapshot.prices, fee_rate)
            projected_nav = projected_cash + sum(max(0.0, value) for value in values.values())
            classes: dict[str, float] = {}
            issuers: dict[str, float] = {}
            if projected_nav > 0:
                for aid, value in values.items():
                    if value <= 0 or aid not in asset_map:
                        continue
                    meta = asset_map[aid]
                    classes[meta.asset_class] = classes.get(meta.asset_class, 0.0) + value
                    issuers[meta.issuer] = issuers.get(meta.issuer, 0.0) + value
                    if value / projected_nav > profile.policy.max_single_asset_weight + 1e-9:
                        violations.append(f"{order.order_id}: single asset concentration")
                if classes.get("EQUITY", 0.0) / projected_nav > profile.policy.max_equity_weight + 1e-9:
                    violations.append(f"{order.order_id}: equity exposure")
                if any(value / projected_nav > profile.policy.max_issuer_weight + 1e-9 for value in issuers.values()):
                    violations.append(f"{order.order_id}: issuer concentration")
                if projected_cash / projected_nav < profile.policy.min_cash_weight - 1e-9:
                    violations.append(f"{order.order_id}: minimum cash")
            holding = portfolio.holdings.setdefault(order.asset_id, Holding())
            portfolio.cash -= order.quantity * order.price + fee
            holding.quantity += order.quantity
            if holding.quantity <= 1e-12:
                portfolio.holdings.pop(order.asset_id, None)
            portfolio.total_fees += fee
    ledger_matches = True
    for cid, expected in reconstructed.items():
        actual = result.portfolios[cid]
        if abs(expected.cash - actual.cash) > 1e-6:
            ledger_matches = False
            violations.append(f"{cid}: cash ledger mismatch")
        for aid in set(expected.holdings) | set(actual.holdings):
            if abs(expected.holdings.get(aid, Holding()).quantity - actual.holdings.get(aid, Holding()).quantity) > 1e-6:
                ledger_matches = False
                violations.append(f"{cid}: holding ledger mismatch for {aid}")
    return PostTradeAudit(len(result.executed_orders), tuple(violations), ledger_matches)
