# Trader Joe's Agent — Broker Integration and Order Lifecycle

**Sprint 2 engineering overview · November 30, 2026**

> **Scope and evidence:** This page summarizes the private agent's reviewed design and current implementation. It does **not** publish operational source code, credentials, account identifiers, order IDs, or real account data. Examples are synthetic illustrations, not actual broker transactions. Offline tests and source inspection are not proof of a completed live paper-broker order lifecycle.

## The broker's responsibility

Trader Joe's Agent performs analysis and eligibility checks before contacting the broker. **Webull** is the broker integration for account/portfolio observations and a controlled paper-order workflow; **Alpaca/IEX** supplies historical market bars to the analysis pipeline. These roles are distinct: market-data collection does not place orders, and a technical signal does not itself authorize a broker action.

The software is designed to evaluate possible actions and then enforce operating permissions, account constraints, safety rules, and persisted state consistency. A proposed trade can be declined even when its technical-analysis score is favorable.

## How and why an order is considered

1. **Collect observations.** The agent requests market bars and constructs an indicator snapshot (including EMA, RSI, MACD, momentum, volatility/ATR, and volume-derived measures). Market data and candidate analysis are separate from brokerage execution.
2. **Build a proposal.** The analysis layer derives an explainable score and proposed entry, stop, and target. These are proposals, not broker orders.
3. **Evaluate the proposal.** The risk layer checks the market session and recent market-bar integrity, sizing, available funds, stops, instrument eligibility, portfolio constraints, and other configured restrictions. The workflow also checks local position and active-order consistency against the broker when relevant.
4. **Require explicit permission.** An operator must deliberately select the paper-enabled session (`ARM PAPER`); ordinary startup begins in SAFE observation mode. A separate per-trade approval and final execution-permission decision are required before the current submission path is reached. Enabling a session never overrides a failed hard safety check.
5. **Persist intent before the API call.** The broker adapter checks for duplicate/unresolved submission state, then saves `SUBMISSION_PENDING` locally before making the paper-broker request. This supports recovery when the outcome of a network call is uncertain.
6. **Submit only when eligible.** The reviewed paper path builds a US equity **BUY LIMIT** order with a DAY time-in-force default and a configured **maximum of five whole shares per paper test order**. It sends the request through the Webull paper client, not a live-money endpoint.
7. **Interpret the acknowledgment.** The adapter checks the response and validates identifying information before recording `SUBMITTED`. A request being submitted does **not** mean that shares have been filled.
8. **Track and reconcile.** Supported local states include pending, submitted, accepted, partially filled, filled, canceled, and rejected. Reconciliation helps distinguish local records from broker-observed orders after restarts or uncertain acknowledgments. The agent should not blindly retry an ambiguous submission.

## When the broker does *not* receive a new order

- The session is in SAFE observation mode or the explicit approval is absent.
- Market/session, portfolio, stop, cash, or other critical safety checks fail.
- Position or order reconciliation is inconsistent, incomplete, or unavailable where required.
- An unresolved local submission exists, or an order identity could be duplicated.
- The order payload violates paper-testing constraints (such as invalid quantities).

A technical BUY-like proposal is therefore not equivalent to a submitted order. Blocking an unsafe or uncertain request is an intended result.

## Order lifecycle diagram

```mermaid
flowchart TD
    A[Market data and analysis] --> B[Proposed trade]
    B --> C{Risk, state and approvals pass?}
    C -- No --> D[BLOCKED: log the reason]
    C -- Yes --> E[Validate paper order and duplicate state]
    E --> F[Persist SUBMISSION_PENDING]
    F --> G[Send request to Webull paper client]
    G --> H{Acknowledgment validated?}
    H -- Yes --> I[Persist SUBMITTED]
    H -- No or uncertain --> J[Preserve uncertainty; reconcile before retry]
    I --> K[Broker status: accepted, partial fill, fill, cancel or reject]
    K --> L[Update local state and audit records]
```

**State terminology:** `SUBMISSION_PENDING` represents a locally recorded attempt made before contacting the broker; `SUBMITTED` represents a validated submission acknowledgment. A `FILLED` state requires a reported executed quantity and fill price. Some transition handling is implemented and tested offline; broker-side end-to-end outcomes remain a separate verification milestone.

## What the developer or instructor would see

The following is **illustrative, sanitized output**, not a captured live/paper broker run:

```text
TRADER JOE'S AGENT — EXAMPLE WALKTHROUGH
Session mode: SAFE OBSERVATION
Market analysis: completed
Trade proposal: available for review
Risk evaluation: reviewed
Execution permission: BLOCKED
Reason: TRADING_DISABLED
Broker submission: NOT ATTEMPTED
```

A second hypothetical paper-authorized scenario illustrates the *sequence*, not a verified execution outcome:

```text
PAPER SESSION — ILLUSTRATIVE ONLY
Operator explicitly armed paper mode
Risk and reconciliation conditions: PASS
Per-trade approval: APPROVED
Paper order limit: no more than 5 whole shares
Local order status: SUBMISSION_PENDING
Broker request: eligible to be attempted
Next required evidence: validated broker acknowledgment / reconciliation
```

**Teaching point:** The program's behavior is observable and explainable even when it refuses to trade. A successful demonstration can show a proposed trade, named rejection reasons, and safe operation without submitting any order.

## Current implementation versus remaining evidence

| Area | Current status | What remains to verify |
| --- | --- | --- |
| Technical proposal and risk evaluation | Implemented in the private codebase | Broader market-data and edge-case regression testing |
| Supervised SAFE / `ARM PAPER` selection | Implemented | Verify each relevant launch and recovery scenario |
| Broker request construction with a five-share cap | Implemented; offline tests reported | Controlled broker-environment request and response |
| Persistent submission and duplicate-attempt protections | Implemented; selected offline tests reported passing | More interrupted-write and ambiguous-acknowledgment cases |
| Broker acknowledgment and local state reconciliation | Implemented; offline tests reported | End-to-end paper broker verification with observed broker state |
| Real paper order submission and subsequent lifecycle | **Not yet confirmed as completed** | Supervised paper submission, acknowledgment, order updates, and restart reconciliation |
| Live-money trading readiness | **Not claimed** | Outside the demonstrated Sprint 2 evidence |

## Safe public demonstration plan

For a course review, first run the public offline CSV analysis and its automated tests. Then demonstrate a **sanitized, non-executing** private workflow: a synthetic trade proposal, risk-check details, the operator permission gate, a named blocked outcome, and representative local order-state transitions driven by mocks. Show an actual paper-broker transaction only if separately authorized and fully verified; do not imply that mock results prove broker execution.

Related: [Architecture Overview](ARCHITECTURE_OVERVIEW.md) · [Sprint 2](../SPRINT_2.md) · [Test Results](../TEST_RESULTS.md) · [Project Roadmap](../projectroadmap.md).

## Sprint 2 final offline verification — November 30, 2026

The private startup gate, OHLCV failure-injection checks and reconciliation contracts have separately passed offline checks. The reconciled private feature branch passed 25/25 approved offline scripts in a separate verification worktree. Neither broker execution nor complete runtime readiness is established. See [Test Results](../TEST_RESULTS.md).
