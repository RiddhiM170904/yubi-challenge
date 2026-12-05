# InvestFlow
### Autonomous Multi-Agent Portfolio Management System

- Candidate Name: Riddhi Mhadgut  
- Institution & Roll Identifier: Vellore Institute of Technology Bhopal | 23BCE10110  
- GitHub Repository Link: https://github.com/RiddhiM170904/yubi-challenge
- Target Commit Hash: 44cc1a61551af954b7f12fd4fcee64fd4256f034



<p align="center">
  <b>Yubi Engineering Campus Challenge | Problem Statement 5</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Problem%20Statement-PS5-blue" />
  <img src="https://img.shields.io/badge/Accounts-50-success" />
  <img src="https://img.shields.io/badge/Simulation-2%20Years-purple" />
  <img src="https://img.shields.io/badge/Compliance%20Breaches-0-brightgreen" />
  <img src="https://img.shields.io/badge/Python-3.11-blue" />
  <img src="https://img.shields.io/badge/Docker-Supported-blue" />
</p>

---

## 1. Overview

**InvestFlow** is a deterministic, policy-aware, multi-agent portfolio management simulator designed to manage 50 independent client investment accounts across a simulated two-year horizon of 504 trading days.

The system autonomously manages client portfolios through specialized agents responsible for:

- Client profiling and investment policies.
- Market intelligence and asset analysis.
- Portfolio allocation and optimization.
- Automated portfolio rebalancing.
- Risk assessment and monitoring.
- Independent compliance validation.
- Simulated trade execution.
- Performance analytics and audit reporting.

### Core Principle

> Portfolio agents can propose investment decisions, but only the independent compliance and execution pipeline can authorize and execute a transaction.

Every proposed transaction is evaluated against the client's investment policy and projected post-trade portfolio before execution.

### What InvestFlow Solves

| Challenge | InvestFlow Solution |
|---|---|
| 50 different client accounts | Independent account-level portfolio agents |
| Different investment objectives | Client-specific Investment Policy Statements |
| Changing market conditions | Seeded market simulation and market intelligence |
| Asset allocation decisions | Policy-aware portfolio optimization |
| Portfolio drift | Automated threshold-based rebalancing |
| Investment suitability | Independent compliance validation |
| Excessive portfolio exposure | Risk and concentration controls |
| Transaction consistency | Controlled execution and accounting |
| Traceability | Complete decision and transaction audit |
| Performance evaluation | Portfolio metrics and benchmark reports |

**Scope:** InvestFlow is a simulated asset-management engineering system. It does not connect to live brokerage accounts or execute real-money transactions. Its zero-breach objective applies to the financial policies and constraints encoded in the simulation.

---

## 2. Project Specifications

| Parameter | Implementation |
|---|---|
| Problem Statement | PS5 – Autonomous Portfolio Management System |
| Project Name | InvestFlow |
| Client Accounts | 50 |
| Simulation Duration | 2 years |
| Trading Days | 504 |
| Asset Universe | 12 simulated instruments |
| Portfolio Management | Account-specific agents |
| Agent Coordination | Master orchestrator |
| Optimization | Policy-aware allocation |
| Rebalancing | Threshold-driven |
| Compliance | Independent fail-closed validation |
| Execution | Simulated transactions |
| Market Data | Seeded synthetic market generator |
| Backend | Python 3.11 |
| Dashboard | Streamlit |
| Testing | Python unittest |
| Deployment | Docker |

---

## 3. System Architecture

InvestFlow follows a modular, event-driven multi-agent architecture.

A master orchestrator coordinates the simulation, while 50 independent portfolio agents manage individual client accounts.

Shared specialist components provide market intelligence, portfolio optimization, compliance validation, execution, monitoring and reporting.

### 3.1 High-Level Architecture

```mermaid
flowchart TD
    START([Start Simulation])

    START --> ORCH["Master Orchestrator<br/>Simulation Clock"]

    ORCH --> MARKET["Market Intelligence Agent<br/>Prices, Returns, Volatility, Liquidity"]

    MARKET --> STATE["Shared Market State"]

    ORCH --> PROFILE["Client Profiles and IPS"]

    PROFILE --> ACCOUNTS["50 Independent Portfolio Agents"]

    STATE --> ACCOUNTS

    ACCOUNTS --> OPT["Portfolio Optimization Engine"]

    OPT --> PROPOSAL["Trade Proposals"]

    PROPOSAL --> COMPLIANCE{"Independent Compliance Gate"}

    COMPLIANCE -->|Approved| EXEC["Execution Agent"]

    COMPLIANCE -->|Rejected| REJECT["Reject and Record Audit"]

    EXEC --> LEDGER["Portfolio State Update<br/>Cash, Holdings, Fees"]

    LEDGER --> MONITOR["Portfolio Monitoring<br/>NAV, Risk, Drawdown"]

    MONITOR --> AUDIT["Audit and Reporting"]

    REJECT --> AUDIT

    AUDIT --> RESULTS["Performance Metrics and Reports"]

    RESULTS --> NEXT{"Next Trading Day?"}

    NEXT -->|Yes| ORCH
    NEXT -->|No| END([Simulation Completed])
```

### 3.2 Multi-Agent Responsibilities

| Agent / Component | Responsibility |
|---|---|
| Master Orchestrator | Coordinates simulation and agent execution |
| Client Profiling | Maintains client profiles and investment policies |
| Market Intelligence | Analyzes prices, returns, volatility and liquidity |
| Portfolio Agents (50) | Independently manage individual accounts |
| Portfolio Optimizer | Generates target allocations and trade proposals |
| Compliance Agent | Validates suitability and policy restrictions |
| Execution Agent | Executes approved transactions |
| Monitoring Agent | Tracks NAV, portfolio risk and allocation drift |
| Audit Agent | Records decisions, rejections and executions |

### 3.3 Account-Level Isolation

Each portfolio agent maintains its own:

- Client profile.
- Investment Policy Statement.
- Cash balance.
- Asset holdings.
- Target allocation.
- Risk limits.
- Transaction history.
- Portfolio performance.

```mermaid
flowchart TD
    M["Shared Market Intelligence"]

    M --> A1["Portfolio Agent 001"]
    M --> A2["Portfolio Agent 002"]
    M --> A3["Portfolio Agent 003"]
    M --> A4["Portfolio Agent 004"]
    M --> A5["Portfolio Agent 005"]
    M --> AN["Portfolio Agent 050"]

    A1 --> P1["CLIENT_001 Portfolio"]
    A2 --> P2["CLIENT_002 Portfolio"]
    A3 --> P3["CLIENT_003 Portfolio"]
    A4 --> P4["CLIENT_004 Portfolio"]
    A5 --> P5["CLIENT_005 Portfolio"]
    AN --> PN["CLIENT_050 Portfolio"]

    style P1 fill:#d1fae5,color:#065f46
    style P2 fill:#dbeafe,color:#1e40af
    style P3 fill:#fef3c7,color:#92400e
    style P4 fill:#fce7f3,color:#9d174d
    style P5 fill:#ede9fe,color:#5b21b6
    style PN fill:#d1fae5,color:#065f46
```

All accounts can access the same market snapshot, but portfolio state and investment decisions remain client-specific.

---

## 4. Client Profiling and Investment Policies

Every client receives a machine-readable Investment Policy Statement (IPS).

The IPS defines the client's financial objective, risk tolerance, investment restrictions and portfolio limits.

### Example Client Profile

```json
{
  "client_id": "CLIENT_001",
  "objective": "capital_preservation",
  "risk_tolerance": "conservative",
  "constraints": {
    "permitted_asset_classes": [
      "GOVERNMENT_BOND",
      "CORPORATE_BOND",
      "GOLD",
      "CASH_EQUIVALENT"
    ],
    "max_equity_weight": 0.20,
    "min_cash_weight": 0.10,
    "max_single_asset_weight": 0.15,
    "max_issuer_weight": 0.30,
    "allow_leverage": false,
    "allow_short_selling": false
  }
}
```

### Client Risk Categories

| Profile | Investment Objective | Risk Category |
|---|---|---|
| Conservative | Capital Preservation | Low |
| Balanced | Controlled Growth | Moderate |
| Growth | Capital Appreciation | High |

The same instrument may be permitted for one client and restricted for another.

Investment decisions are therefore generated using individual client policies rather than a universal allocation strategy.

---

## 5. Portfolio Management Engine

The portfolio optimization engine calculates suitable target allocations and generates proposed transactions.

### Portfolio Workflow

```mermaid
flowchart TD
    A["Client Portfolio"] --> B["Read Investment Policy"]
    B --> C["Get Current Market Data"]
    C --> D["Calculate Current Allocation"]
    D --> E["Calculate Target Allocation"]
    E --> F["Measure Allocation Drift"]
    F --> G{"Rebalancing Required?"}

    G -->|No| H["Maintain Existing Portfolio"]

    G -->|Yes| I["Generate Sell Proposals"]
    I --> J["Generate Buy Proposals"]
    J --> K["Submit for Compliance"]
```

### 5.1 Portfolio Valuation

The portfolio net asset value is:

\[
NAV_t = Cash_t + \sum_{i=1}^{n}q_{i,t}P_{i,t}
\]

Where:

- \(q_{i,t}\): Quantity of asset \(i\).
- \(P_{i,t}\): Current market price.
- \(NAV_t\): Total portfolio value.

### 5.2 Asset Allocation

\[
w_{i,t} =
\frac{q_{i,t}P_{i,t}}{NAV_t}
\]

### 5.3 Allocation Drift

\[
Drift_{i,t}=w_{i,t}-w_{i,target}
\]

The optimizer compares actual allocation with target allocation and identifies positions requiring adjustment.

### 5.4 Optimization Considerations

The target allocation mechanism considers:

- Client risk category.
- Expected market movement.
- Portfolio risk.
- Current holdings.
- Available capital.
- Asset eligibility.
- Maximum exposure.
- Transaction costs.
- Rebalancing thresholds.

### 5.5 Automated Rebalancing

InvestFlow uses threshold-based rebalancing.

1. Calculate current asset weights.
2. Compare them with target weights.
3. Identify allocations outside configured bands.
4. Calculate corrective transaction quantities.
5. Generate sell proposals before buy proposals.
6. Validate all proposed transactions.
7. Execute only approved transactions.
8. Recalculate portfolio allocation.

---

## 6. Market Simulation Engine

The market simulation engine provides financial market conditions for the 50 portfolio agents.

### 6.1 Asset Universe

The initial simulation uses 12 synthetic instruments across multiple categories.

| Instrument Category | Purpose |
|---|---|
| Government Bonds | Lower-risk fixed-income exposure |
| Corporate Bonds | Credit-sensitive fixed-income exposure |
| Equity Instruments | Market-linked growth exposure |
| Gold | Alternative asset exposure |
| Real Assets | Diversification |
| Cash Equivalents | Liquidity and reserve management |

### 6.2 Market Data Processing

The market intelligence component generates and processes:

- Asset prices.
- Daily returns.
- Rolling volatility.
- Liquidity conditions.
- Market regime information.
- Market events.

### 6.3 Market Scenarios

```mermaid
flowchart TD
    S["Synthetic Market Generator"]

    S --> N["Normal Market"]
    S --> V["High Volatility"]
    S --> B["Market Shock"]
    S --> R["Recovery / Changing Conditions"]

    N --> D["Daily Market Snapshot"]
    V --> D
    B --> D
    R --> D

    D --> P["50 Portfolio Agents"]
    P --> M["Portfolio Monitoring"]
```

The reference market generator includes:

| Scenario | Behavior |
|---|---|
| Normal Market | Standard simulated price movements |
| High Volatility | Increased fluctuations |
| Day-252 Market Shock | Simulated market shock |
| Defensive Bond Behavior | Government bonds behave defensively during the reference shock |

### 6.4 Additional Simulation Mechanics

The engine also models:

- Transaction costs.
- Liquidity-aware order limits.
- Threshold-based rebalancing.
- Simulated client withdrawals.
- Daily portfolio valuation.
- Risk monitoring.

The seeded generator allows reproducible experiments.

Changing the random seed, number of clients or simulation horizon produces a different generated run.

---

## 7. Compliance and Risk Management

Compliance is the most important control boundary in InvestFlow.

The portfolio optimizer can recommend transactions, but it cannot authorize them.

Every proposed order must pass the independent compliance engine.

### 7.1 Compliance Validation Workflow

```mermaid
flowchart TD
    A["Trade Proposal"] --> B["Validate Client and IPS"]

    B --> C{"Policy Available?"}

    C -->|No| R["Reject Transaction"]

    C -->|Yes| D{"Asset Eligible?"}

    D -->|No| R

    D -->|Yes| E["Calculate Projected Portfolio"]

    E --> F["Check Asset and Issuer Exposure"]

    F --> G["Check Cash and Liquidity"]

    G --> H["Check Risk and Trading Restrictions"]

    H --> I{"All Rules Passed?"}

    I -->|No| R

    I -->|Yes| AP["Approve Transaction"]

    AP --> EX["Execution Agent"]

    EX --> POST["Post-Trade Validation"]

    POST --> AUDIT["Audit Record"]

    R --> AUDIT
```

### 7.2 Compliance Rules

| Rule | Validation |
|---|---|
| Policy Completeness | Required investment policy must be available |
| Asset Eligibility | Instrument must be permitted |
| Equity Exposure | Must remain below client-specific limit |
| Single Asset Exposure | Individual asset concentration restricted |
| Issuer Concentration | Issuer exposure restricted |
| Minimum Cash | Required cash reserve maintained |
| Available Funds | Purchases must be affordable |
| Liquidity | Orders must respect configured liquidity limits |
| Short Selling | Unauthorized short positions rejected |
| Leverage | Unauthorized borrowing rejected |
| Price Freshness | Stale market data cannot authorize a new trade |
| Quantity Validation | Invalid signed quantities rejected |

### 7.3 Fail-Closed Execution

If required market or policy information is missing, incomplete or invalid, the proposed order is rejected.

A rejected order:

- Does not execute.
- Does not change account cash.
- Does not modify asset holdings.
- Generates an audit event.
- Preserves the reason for rejection.

### 7.4 Core System Invariants

| ID | Invariant | Expected Result |
|---|---|---|
| INV-01 | No Unapproved Execution | Every fill requires approval |
| INV-02 | Account Isolation | No cross-account mutation |
| INV-03 | No Negative Cash | Invalid purchases rejected |
| INV-04 | No Unauthorized Shorting | Negative holdings prevented |
| INV-05 | Asset Eligibility | Restricted assets cannot be purchased |
| INV-06 | Allocation Bounds | Projected exposure respects policy |
| INV-07 | Issuer Concentration | Client limits enforced |
| INV-08 | Minimum Cash | Required cash reserve maintained |
| INV-09 | Duplicate Protection | Duplicate requests cannot create unintended fills |
| INV-10 | Atomic Execution | Failed execution cannot partially update account state |
| INV-11 | Data Freshness | Stale data blocks new orders |
| INV-12 | Auditability | All decisions and executions are recorded |

**Primary success criterion:** Zero executed transactions that violate the policies encoded in the simulation.

---

## 8. Transaction Execution

The execution agent is the only component allowed to mutate account financial state.

### Execution Sequence

```mermaid
sequenceDiagram
    participant P as Portfolio Agent
    participant O as Optimizer
    participant C as Compliance Agent
    participant E as Execution Agent
    participant L as Portfolio Ledger
    participant A as Audit Agent

    P->>O: Request target allocation
    O-->>P: Generate trade proposal
    P->>C: Submit proposed transaction

    C->>C: Validate projected portfolio

    alt Trade Approved
        C-->>E: Approved order and approval reference
        E->>E: Validate order and duplicate protection
        E->>L: Apply transaction atomically
        L-->>E: Execution result
        E->>A: Record successful execution
    else Trade Rejected
        C-->>P: Rejection reason
        C->>A: Record rejected proposal
    end
```

### Transaction Lifecycle

```mermaid
stateDiagram-v2
    [*] --> PROPOSED
    PROPOSED --> VALIDATING
    VALIDATING --> REJECTED: Policy Failed
    VALIDATING --> APPROVED: All Rules Passed
    APPROVED --> EXECUTING
    EXECUTING --> EXECUTED: Successful Fill
    EXECUTING --> FAILED: Execution Error
    REJECTED --> [*]
    EXECUTED --> [*]
    FAILED --> [*]
```

The execution process accounts for transaction costs, cash availability, holdings and weighted average cost.

Duplicate-order protection prevents repeated requests from creating unintended duplicate transactions.

---

## 9. Performance and Risk Analytics

InvestFlow calculates financial performance at individual-account and consolidated levels.

| Metric | Purpose |
|---|---|
| NAV | Total portfolio value |
| Total Return | Overall portfolio gain/loss |
| Average Return | Average client performance |
| Volatility | Portfolio return variability |
| Sharpe Ratio | Risk-adjusted return |
| Value at Risk | Loss threshold at selected confidence |
| CVaR | Average tail loss |
| Maximum Drawdown | Largest peak-to-trough decline |
| Transaction Fees | Total execution costs |

The results are available through the CLI and optional dashboard.

---

## 10. Technology Stack

| Component | Technology |
|---|---|
| Core Engine | Python 3.11 |
| Data Models | Python Dataclasses |
| Market Simulation | Python Seeded Random Generator |
| Portfolio Management | Custom Python Modules |
| Optimization | Custom Deterministic Logic |
| Compliance | Python Rule Engine |
| Execution | Python |
| Financial Analytics | Python Standard Library |
| Dashboard | Streamlit |
| Visualization | Streamlit Charts |
| Testing | unittest |
| Containerization | Docker |

The core evaluation engine uses Python's standard library and does not install application packages during Docker initialization.

The optional dashboard dependencies are separately specified in `requirements.txt`.

---

## 11. Repository Structure

```text
investflow-yubi/
│
├── README.md
├── SUBMISSION.md
├── Dockerfile
├── .dockerignore
├── pyproject.toml
├── requirements.txt
│
├── src/
│   ├── cli.py
│   ├── models.py
│   ├── profiles.py
│   ├── market.py
│   ├── optimizer.py
│   ├── compliance.py
│   ├── execution.py
│   ├── simulation.py
│   ├── metrics.py
│   └── dashboard.py
│
└── tests/
    └── test_invariants.py
```

### Source Code Responsibilities

| File | Responsibility |
|---|---|
| `cli.py` | Headless evaluation entrypoint |
| `models.py` | Client, policy, asset, order and audit models |
| `profiles.py` | Synthetic client generation |
| `market.py` | Market data and scenario generation |
| `optimizer.py` | Allocation and trade proposals |
| `compliance.py` | Independent suitability validation |
| `execution.py` | Transaction execution and accounting |
| `simulation.py` | Master orchestrator and simulation loop |
| `metrics.py` | Financial performance metrics |
| `dashboard.py` | Streamlit visualization |
| `test_invariants.py` | Automated system invariant tests |

---

## 12. Installation and Execution

### Prerequisites

- Docker
- Git

### One-Command Evaluator Execution

Build and run the complete simulation:

```bash
docker build --pull -t investflow . && docker run --rm investflow
```

The Docker image uses:

```dockerfile
FROM python:3.11.11-slim-bookworm
```

The default execution runs all 50 synthetic client accounts over 504 trading days.

### Expected Output

```text
InvestFlow simulation complete: 50 accounts / 504 days
fills=515 rejected=3243 compliance_breaches=0
accounts_completed=50/50
```

The reference execution is designed to complete within the challenge's three-minute requirement.

### Run Locally

```bash
python src/cli.py --days 504 --seed 7 --clients 50
```

### Run Automated Tests

**Windows PowerShell**

```powershell
$env:PYTHONPATH="src"
python -m unittest discover -s tests -v
```

**Linux / macOS**

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

### Launch Optional Dashboard

Install dashboard dependencies:

```bash
pip install -r requirements.txt
```

Start Streamlit:

```bash
streamlit run src/dashboard.py
```

---

## 13. Reference Simulation Results

**Reference Command:**

```bash
python src/cli.py --days 504 --seed 7 --clients 50
```

### Consolidated Results

| Metric | Reference Result |
|---|---:|
| Accounts Completed | 50 / 50 |
| Filled Orders | 515 |
| Rejected Orders | 3,243 |
| Compliance Breaches | 0 |
| Runtime | 1.8 seconds |
| Average Final NAV | ₹1,057,307.95 |
| Average Return | 5.7472% |
| Average Volatility | 3.5736% |
| Average Sharpe Ratio | 0.744 |
| Average 95% CVaR Loss | 0.4753% |
| Average Maximum Drawdown | -3.4931% |
| Total Transaction Fees | ₹23,312.93 |

### Risk-Profile Performance

| Profile | Average Return | Sharpe Ratio | Average Max Drawdown |
|---|---:|---:|---:|
| Conservative | 1.9975% | 0.506 | -2.9808% |
| Balanced | 7.5801% | 0.865 | -3.7199% |
| Growth | 7.7839% | 0.869 | -3.7963% |

### Results Interpretation

- All 50 accounts completed the reference simulation.
- The compliance engine rejected 3,243 proposed transactions.
- Zero executed compliance breaches were reported.
- Different client risk profiles produced different portfolio outcomes.
- Transaction costs were incorporated into simulated execution.

> Results are synthetic benchmark outputs for seed 7, not predictions of live investment performance.

---

## 14. Dashboard

The optional Streamlit dashboard provides four major views.

| Dashboard | Features |
|---|---|
| Overview | Account count, total portfolio value, returns and risk statistics |
| Portfolio Lab | Client holdings, allocation and performance |
| Architecture & Controls | Agent workflow, investment policies and compliance controls |
| Audit Trail | Transaction approvals, rejections and execution records |

### Dashboard Workflow

```mermaid
flowchart TD
    A["Simulation Engine"] --> B["Simulation Results"]
    B --> C["Portfolio Metrics"]
    B --> D["Audit Records"]
    B --> E["Compliance Statistics"]

    C --> F["Streamlit Dashboard"]
    D --> F
    E --> F

    F --> G["Overview"]
    F --> H["Portfolio Lab"]
    F --> I["Architecture & Controls"]
    F --> J["Audit Trail"]
```

The dashboard visualizes the engine's actual outputs. It does not independently authorize transactions.

---

## 15. Testing and Validation

InvestFlow includes automated tests for the core financial and compliance invariants.

### Test Coverage

| Test | Expected Behavior |
|---|---|
| Deterministic Replay | Same seed and inputs reproduce results |
| Account Isolation | No cross-account state mutation |
| Negative Cash Prevention | Invalid purchases rejected |
| Short Position Prevention | Unauthorized short holdings rejected |
| Duplicate Order Protection | Repeated requests do not create duplicate fills |
| Concentration Enforcement | Excessive exposure rejected |
| Fee Reservation | Fees included in available-funds validation |
| Weighted Average Cost | Position accounting updated correctly |
| Compliance Rejection | Rejected orders do not mutate holdings |
| Audit Recording | Rejections and executions recorded |

### Adversarial Scenarios

```mermaid
flowchart TD
    A["Adversarial Test Suite"]

    A --> B["Market Crash"]
    A --> C["High Volatility"]
    A --> D["Restricted Asset"]
    A --> E["Insufficient Funds"]
    A --> F["Duplicate Transaction"]
    A --> G["Incomplete Policy"]
    A --> H["Stale Market Data"]
    A --> I["Excessive Concentration"]

    B --> R["Risk and Compliance Validation"]
    C --> R
    D --> R
    E --> R
    F --> R
    G --> R
    H --> R
    I --> R

    R --> V["Verify Invariants"]
    V --> O["Pass / Reject / Audit"]
```

A rejected transaction must never modify the account's cash or holdings.

---

## 16. Scalability and Architectural Trade-Offs

InvestFlow uses a modular monolith because the reference workload consists of 50 accounts and 504 daily simulation steps.

This approach simplifies execution, reproducibility and debugging without introducing unnecessary distributed infrastructure.

### Architectural Trade-Offs

| Decision | Benefit | Trade-Off |
|---|---|---|
| Modular Monolith | Simple deployment and testing | Less independent service scaling |
| Deterministic Agents | Reproducibility and explainability | Less language-model-driven flexibility |
| Shared Market State | Avoids duplicate market calculations | Requires controlled access |
| Independent Account State | Financial isolation | Separate processing requirements |
| Fail-Closed Compliance | Blocks unvalidated orders | Can temporarily stop valid trading |
| Synthetic Market Data | Reproducible testing | Not a perfect real-market representation |
| Daily Simulation | Efficient two-year evaluation | Does not model intraday behavior |

### Scaling to 10× Workload

A potential increase from 50 to 500 accounts would introduce additional computational and storage demands.

| Bottleneck | Proposed Improvement |
|---|---|
| Portfolio Optimization | Cache shared market statistics and parallelize independent accounts |
| Compliance Validation | Batch validation and cache policy data |
| Audit Persistence | Batch writes and partition historical records |
| Simulation Processing | Introduce worker-based parallel account processing |
| Market Data | Centralize shared snapshots and optimize historical storage |

The current implementation prioritizes correctness and explainability over premature distributed infrastructure.

---

## 17. Engineering Principles

InvestFlow follows eight core engineering principles:

1. **Policy Before Performance:** Investment optimization cannot override client restrictions.
2. **Separation of Concerns:** Recommendation, authorization and execution remain independent.
3. **Account Isolation:** Every client maintains independent financial state.
4. **Deterministic Decisions:** Reproducible inputs produce reproducible results.
5. **Fail-Closed Execution:** Missing validation cannot authorize a trade.
6. **Complete Auditability:** Every proposal, approval, rejection and execution is traceable.
7. **Measurable Correctness:** Financial and compliance invariants are verified through automated tests.
8. **Modular Scalability:** Components can be optimized or extended without redesigning the entire system.

---

## 18. Future Enhancements

Potential extensions include:

- Advanced constrained portfolio optimization.
- Additional risk models and stress-testing methods.
- Historical market data integration.
- More granular asset eligibility and credit-risk policies.
- Parallel processing of independent accounts.
- Expanded audit and explainability reports.
- Client-specific performance benchmarking.
- Additional market scenarios and out-of-sample validation.

These are future extensions and are not prerequisites for the current reference implementation.

---

## 19. Conclusion

InvestFlow demonstrates a deterministic, policy-aware multi-agent approach to autonomous portfolio management across 50 independent client accounts.

By combining client-specific investment policies, market intelligence, portfolio optimization, automated rebalancing, independent compliance validation, simulated execution and continuous monitoring, the system provides an integrated framework for managing portfolios across a reproducible two-year horizon.

Its central engineering contribution is the separation of investment recommendations from transaction authorization.

Every proposed transaction is validated against the client's policy before execution, while financial decisions, rejections and transaction outcomes remain auditable.

**InvestFlow aims to demonstrate autonomous portfolio management, financial risk awareness, account isolation, deterministic execution and zero executed compliance breaches within the defined simulation constraints.**

---

<p align="center">
  <b>InvestFlow</b><br/>
  Intelligent Portfolio Management. Account-Specific Decisions. Compliance by Design.
  <br/><br/>
  <b>Yubi Engineering Campus Challenge | Problem Statement 5</b>
</p>
