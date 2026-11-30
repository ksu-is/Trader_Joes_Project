# Architecture Overview — Trader Joe's Agent

This document describes the project at a **capability level**. It is a high-level model of the private agent and public coursework demonstration, not an exported execution architecture or a claim that every possible failure path has been validated.

```mermaid
flowchart TD
  A[Market data collection] --> B[Market data integrity checks]
  B -->|Suitable for analysis| C[Indicators: trend, momentum, volatility, volume]
  B -->|Rejected or uncertain| H[Block and record reason]
  C --> D[Analysis and explainable proposal]
  D --> E[Portfolio and risk evaluation]
  E -->|Not permitted| H
  E -->|Permitted to proceed| F[Operator authorization and execution boundary]
  F -->|Not authorized| H
  F -->|Authorized paper workflow only| G[Order state and reconciliation]
  G --> I[Audit journal and review]
  H --> I
```

## Main responsibilities

| Layer | Responsibility | Evidence status |
| --- | --- | --- |
| Market data | Retrieve OHLCV history and reject invalid full-history observations before indicators | Historical integrity gate integrated privately; session/feed-aware numeric quality measurements remain pending |
| Indicator computation | Calculate EMA, RSI, MACD, ATR, and volume/momentum measures | Implemented privately; public calculations independently exercised |
| Analytical interpretation | Score observations, explain reasons, propose entry/risk levels | Implemented privately; does not itself authorize an order |
| Risk controls | Evaluate timing, market-data integrity, available funds, portfolio restrictions, and other gates | Implemented privately; continuing failure-path tests |
| Supervised execution | Require deliberate authorization and check order-state safeguards | Developed privately; genuine paper-broker lifecycle not yet fully verified |
| Persistence and auditing | Record decisions, order state, uncertain outcomes, and recovery/reconciliation evidence | Implemented privately; further adverse-case testing planned |

## Public versus private boundaries

**Public `demo/` and `tests/`:** Synthetic historical CSV examples, pure-Python numerical analysis, a CLI, and automated tests. No credentials, account information, private trading logic, or broker submission.

**Private Trader Joe's Agent:** Operational adapters, account state, broker-facing workflows, approval rules, risk gates, order persistence, and detailed journal/recovery tests. These remain separate from the educational code.

## Reliability and evidence rules

- A computed indicator is **not** a trading signal or execution permission.
- A passed offline mock test is **not** evidence of a broker-confirmed order.
- Missing, invalid, or ambiguous operational state must not silently result in execution permission.
- Public demonstration output should come from synthetic datasets. Private account and credential details must not be included in the course repository.

Read the [Sprint 2 summary](../SPRINT_2.md) for specific additions, discovered discrepancies, and pending integration work.


## Sprint 2 quality-policy boundary

The production-facing private paths now apply **raw OHLCV integrity validation before indicator computation**. This is a hard PASS/FAIL gate; missing, corrupt or inconsistent observations cannot be accepted based on a high trading candidate score.

A separate **Balanced V1 quality policy** has been implemented and tested privately, using historical coverage (30), freshness (25), session completeness (20), volume reliability (15) and feed consistency (10). Below 75 would block candidate scoring; 75–89.99 would allow a warning; 90+ would pass without a quality warning. Missing factor measurements remain **UNRATED**. The numeric policy is **not yet integrated into the scanner** because exchange/session-aware factor measurements require further development.

Quality eligibility never substitutes for portfolio, human authorization, runtime trading permission, startup safety or broker reconciliation checks. Details and evidence: [Sprint 2](../SPRINT_2.md) and [Test Results](../TEST_RESULTS.md).

## Sprint 2 final offline verification — November 30, 2026

The private startup gate, OHLCV failure-injection checks and reconciliation contracts have separately passed offline checks. The reconciled private feature branch passed 25/25 approved offline scripts in a separate verification worktree. Neither broker execution nor complete runtime readiness is established. See [Test Results](../TEST_RESULTS.md).
