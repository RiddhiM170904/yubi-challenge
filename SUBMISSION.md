# Problem 5 – Autonomous Portfolio Management System

**Project Name:** InvestFlow – Multi-Agent Autonomous Portfolio Management System

**Candidate Name:** Riddhi Mhadgut  
**Institution & Roll Identifier:** Vellore Institute of Technology Bhopal | 23BCE10110  
**GitHub Repository Link:** https://github.com/RiddhiM170904/yubi-challenge  
**Target Commit Hash:** 44cc1a61551af954b7f12fd4fcee64fd4256f034

## 1. Problem Definition

InvestFlow autonomously manages 50 independent synthetic client portfolios over 504 simulated trading days. Each policy defines objectives, risk capacity, liquidity, permitted assets, cash reserves, concentration limits and rebalancing thresholds. The success condition is zero unsuitable executed trades with deterministic replay and complete auditability.

## 2. Solution Approach and Use Case

The orchestrator publishes one immutable market snapshot per day. Market intelligence calculates prices, returns, volatility, liquidity and regimes. Each isolated account agent uses its own policy and holdings; the optimizer proposes drift-triggered allocations with sells before buys. An independent gate projects the full post-trade state and checks fees, restrictions, price freshness, liquidity, order size, leverage, shorting, equity, issuer, asset and cash limits. Only approved orders reach atomic execution; rejections cannot mutate state. Deterministic rules, rather than an LLM, control authorization.

## 3. User Interface Design

The optional Streamlit dashboard provides:

- **Overview:** NAV trajectories, risk/return, execution quality and rejection reasons.
- **Portfolio Lab:** Holdings, weights, NAV history and risk metrics.
- **Architecture & Controls:** Agent workflow, policy controls and audit status.
- **Audit Trail:** Filterable fills, rejections, withdrawals and warnings.

The primary evaluator workflow remains headless through Docker.

## 4. System Architecture and Technical Approach

The deterministic modular monolith uses typed models for clients, policies, assets, holdings, orders and audit events. A seeded generator simulates 12 instruments and normal, high-volatility, crash, rate, credit, liquidity and withdrawal scenarios. Metrics use cash-flow-adjusted time-weighted return, 252-day CAGR, annualized daily volatility, zero-risk-free-rate Sharpe, historical 95% CVaR loss and daily-NAV drawdown. An independent auditor reconstructs every fill and compares cash and holdings with the final ledger.

## 5. Invariants and Edge Conditions

The system guarantees:

- No execution without approval, negative cash, unauthorized shorts, duplicate fills, stale prices, restricted buys, concentration breaches or equity-limit breaches.
- Atomic account updates, account isolation, ledger reconciliation and fail-closed behavior for missing policy, stale data or unavailable compliance service.

Tests cover replay, isolation, concentration, restricted assets, missing policies, stale prices, duplicate orders, service failure, fees, weighted cost and market shocks.

## 6. Empirical Benchmarks and Performance Metrics

**Reference:** Python 3.11, seed 7, 50 accounts, 12 instruments, 504 synthetic trading days.

| Metric | Result |
|---|---:|
| Accounts completed | 50/50 |
| Filled orders | 515 |
| Rejected orders | 50 |
| Post-trade breaches | 0 |
| Ledger reconciliation | Passed |
| Runtime | 1.736 seconds |
| Average final NAV | ₹1,059,771.57 |
| Average cumulative return | 6.1371% |
| Average annualized return | 3.0170% |
| Average volatility | 3.6138% |
| Average Sharpe ratio | 0.821 |
| Average 95% CVaR loss | 0.4776% |
| Maximum drawdown | -3.3663% |
| Transaction fees | ₹23,311.82 |
| Risk warnings | 267 deduplicated incidents |

Across 30 seeds, all runs had zero post-trade breaches and ledger failures; returns ranged from -0.39% to 16.84%, averaging 6.27%.

For seed 7, strategy benchmarks produced:

- Static allocation: 3.785% return, Sharpe 0.428.
- Monthly rebalancing: 6.267% return, Sharpe 0.841.
- InvestFlow adaptive: 6.137% return, Sharpe 0.821.

## 7. Trade-Off Analysis and Scalability Limits

A modular monolith improves deployment and reproducibility; deterministic agents trade natural-language flexibility for control. At 10× scale, optimization, compliance throughput and audit storage are bottlenecks. Remedies are cached statistics, batched validation, parallel account workers and partitioned audit storage. Daily frequency prioritizes correctness over intraday microstructure.

## 8. AI Assistance Audit Log

OpenAI Codex assisted with scaffolding, review and documentation. An early version checked order quantity without projected concentration; an adversarial test exposed it, so validation moved into the independent gate. No LLM authorizes or executes transactions.
