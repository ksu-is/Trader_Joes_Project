# Trader Joe's Agent
### Engineering Development Portfolio | Python Trading-Agent Project

**A public engineering record of Trader Joe's Agent: what has been built, how it is being tested, and what comes next.**

Trader Joe's Agent is an ongoing Python software engineering project that combines market analysis, candidate discovery, supervised operation, operational safeguards, and reliability testing. This repository is its **coursework-facing development portfolio**, not the operational trading engine.

> **Earlier November 30 snapshot (superseded by the final verification below):** Historical OHLCV integrity checks are integrated ahead of private indicator calculations; the approved private offline regression was **25/25 PASS** after integration. Separate developer-reported results include **15/15 OHLCV validation tests**, **11/11 Balanced V1 policy tests**, and **24/24 synthetic indicator-parity checks**. Numeric quality scoring is **not yet enforced in the scanner**; real broker execution remains unverified.

## Project at a glance

| Metric | Reviewed evidence | Interpretation |
| --- | --- | --- |
| **Historical private inventory: 29 test modules** | Reviewed November 17, 2026 | Inventory later grew; the approved offline regression retains 25 scripts, excluding actual broker-integration scenarios |
| **25/25 approved offline scripts passed** | Developer-run November 30 in a separate reconciled worktree; revision `bac9e700` | Script-level regression evidence; not real broker execution or measured coverage |
| **Persistent offline regression runner** | Records per-script exit codes, success markers, timestamped logs, summary CSV/JSON, and tested Git revision | Repeatable developer-local evidence; not independent public-repository CI |
| **First Git record: October 7, 2026** | Earliest previously reviewed private commit | Project work may have started earlier |
| **Paper submission readiness** | Pre-submission paper testing reported by developer | No actual broker paper-order submission or acknowledgment verified end-to-end |

See [Test Results](TEST_RESULTS.md), [Development History](DEVELOPMENT_HISTORY.md), and [Engineering Achievements](ENGINEERING_ACHIEVEMENTS.md) for scope and historical context.

## Engineering capabilities

The descriptions below explain what the major development areas accomplish and how mature they are.

| Area | What it addresses | Current maturity |
| --- | --- | --- |
| **Technical market analysis** | Trend, momentum, volatility, and volume-related observations | Implemented; broader validation ongoing |
| **Opportunity discovery** | Identifying candidates for further evaluation | Implemented; broader validation ongoing |
| **Portfolio and safety review** | Evaluating proposed activity against protective conditions | Implemented; selected offline tests reported passing |
| **Operator oversight** | Supporting deliberate permission and supervision | Implemented; further integrated verification planned |
| **Paper integration** | Interacting with a controlled broker-testing environment | Developed; real paper lifecycle not fully verified |
| **Persistence and recovery** | Supporting state consistency across interruptions | Implemented; hardening ongoing |
| **Auditability** | Retaining relevant records for troubleshooting and review | Implemented; failure-path testing ongoing |

### Technical analysis: deeper overview

The private implementation includes established indicator families such as **moving averages, RSI, MACD, momentum, volatility measurements, and volume-related measures**. These answer different analytical questions: whether observations suggest a trend, whether recent movement has momentum, how variable price behavior is, and whether trading activity merits closer examination.

**Explore:** [Market Analysis & Indicators](docs/MARKET_ANALYSIS.md) explains the indicator families and their analytical purposes.

### Risk and operational safety: deeper overview

The risk-management work covers broad concerns applicable to trading software, including **position and portfolio exposure, available cash, account constraints, data integrity, operating permissions, and responses to uncertain state**. The purpose is to make failure and uncertainty explicit rather than silently treating them as permission to continue.

**Explore:** [Risk Management & Safety](docs/RISK_AND_SAFETY.md) describes the safeguards, engineering challenges, and evidence status.

## Quality assurance and regression testing

On **November 17, 2026**, the developer ran a permanent, allowlisted offline regression runner on the private codebase: **25 selected scripts passed, none failed, and the runner exited with code 0**. The run is associated with private Git revision `53c30cf3ebc796194b629290b4634c3456052853` and a timestamped local report. Four real Webull paper-integration scripts are deliberately excluded from the automatic offline suite.

The expanded suite covers execution permissions, explicit human authorization, order transitions, mock submission guards, duplicate prevention, simulated timeout and ambiguous-acknowledgment handling, persistence, reconciliation, journal records, fill handling, and recovery scenarios. Several older scenario tests were revised to use temporary state and mocked interactions rather than normal application data.

**Scope:** The historical November 17 record remains valid, and a fresh 25/25 offline script run was reported on November 30 after the private OHLCV integration. The private startup integrity gate is now implemented and separately tested; neither it nor passing offline scripts authorize an order. This is not coverage, independent CI certification or evidence of broker-confirmed submissions.

[Read the recorded results and limitations](TEST_RESULTS.md).

## Development journey

| Period | Publicly documented milestone |
| --- | --- |
| **October 7–8, 2026** | Initial Python codebase recorded in Git |
| **October 13–15, 2026** | Expanded safeguards, state handling, integration support, and testing |
| **October 20–26, 2026** | Continued controlled-operation and recovery hardening |
| **November 16, 2026 (Eastern)** | Test-harness refinements and a reconciliation control-flow correction |
| **November 17, 2026** | Offline Baseline 4: 25/25 scripts passed; persistent fail-on-error reporting added; six scenario scripts isolated |
| **November 30, 2026** | Startup integrity, OHLCV failure injection, reconciliation contracts and isolated regression verification |
| **Next** | Release integration, sanitized coursework demonstration and separate paper lifecycle verification |

[Full Git-backed development history](DEVELOPMENT_HISTORY.md) · [Engineering achievements](ENGINEERING_ACHIEVEMENTS.md) · [Engineering changelog](CHANGELOG.md)

## Engineering achievements: challenges and solutions

The development history is more than a list of features. Several milestones addressed difficult questions about safe operation, interruptions, and testing an evolving application:

- **October 20 — Safer startup:** Introduced deliberate operator authorization and a non-executing observation mode so a fresh launch does not itself imply permission to act.
- **October 26 — Persistence and recovery:** Strengthened state preservation, duplicate-operation protection, and tests for uncertain outcomes across interruptions and separate processes.
- **November 16 — Defect correction and test maintenance:** Corrected a reconciliation control-flow issue and updated regression harnesses to better reflect current safety expectations.
- **November 17 — Repeatable offline verification:** Repaired two outdated test assumptions, isolated six scenario scripts, and recorded a 25/25 passing run with a persistent regression runner.

November 17 Baseline 4 supersedes the earlier incomplete-suite status for the **25-script offline allowlist**, while real broker execution remains unverified.

[Read the engineering case studies](ENGINEERING_ACHIEVEMENTS.md) for the challenge, change, engineering lesson, and evidence behind each milestone. The [Engineering Decision Log](DECISION_LOG.md) explains important alternatives, tradeoffs, and why certain upgrades were postponed.

The early design history also includes decisions shaped by hands-on testing: separating analytical proposals from risk-based position sizing, supporting fractional quantities, making constraints explainable, and preserving authorization over protected holdings. [The Decision Log](DECISION_LOG.md) records what the conversations established and what later private implementation review confirmed.

## Future visual companion: the Chimp Office

Imagine a lively 2D office staffed by little cartoon chimps: one watches monitors, another studies charts, a safety officer dramatically stamps **BLOCKED**, and someone is always sneaking off for coffee. Even between meaningful events, the room would feel alive with idle animations, character routines, and playful interactions.

The **Chimp Office** is an optional Phaser 4 concept meant to make Trader Joe's more fun to watch, especially on a second monitor. It would portray high-level application states without taking operational control. An initial Phaser 4 package exists, but the playable office is **not yet built**.

[Step inside the proposed Chimp Office](docs/CHIMP_OFFICE_CONCEPT.md)

## Upcoming priorities

1. Preserve the verified isolated 25-script baseline and completed OHLCV failure-injection tests.
2. Build exchange-session- and feed-aware quality measurements before considering Balanced V1 scanner threshold enforcement.
3. Complete private release integration and retain scoped Sprint 2 evidence.
4. Prepare a sanitized, non-executing synthetic-data demonstration for coursework.
5. Separately plan controlled paper-broker lifecycle verification; no real submission is established by the offline suite.

[Full semester roadmap](projectroadmap.md) · [Sprint 1](SPRINT_1.md)

## Project documents

| Resource | Purpose |
| --- | --- |
| [Development Status](DEVELOPMENT_STATUS.md) | Capability-level maturity and remaining verification |
| [Development History](DEVELOPMENT_HISTORY.md) | Dated milestones derived from private Git evidence |
| [Engineering Achievements](ENGINEERING_ACHIEVEMENTS.md) | Detailed challenge–solution case studies drawn from recorded development |
| [Engineering Decision Log](DECISION_LOG.md) | Why approaches were chosen, deferred, or reconsidered |
| [Sprint 1 Retrospective](SPRINT_1_RETROSPECTIVE.md) | Working reflection on decisions, challenges, lessons, and next sprint |
| [Test Results](TEST_RESULTS.md) | Test-module count, scoped results, and gaps |
| [Market Analysis & Indicators](docs/MARKET_ANALYSIS.md) | High-level technical explanation of analytical tools |
| [Risk Management & Safety](docs/RISK_AND_SAFETY.md) | Safeguards, uncertainty, and reliability principles |
| [Chimp Office Concept](docs/CHIMP_OFFICE_CONCEPT.md) | Animated workplace vision, personalities, and proposed Phaser 4 milestones |
| [Changelog](CHANGELOG.md) | Engineering corrections and progress |
| [Roadmap](projectroadmap.md) | Completed work, sprint objectives, and future work |
| [Research](RESEARCH.md) | Comparative research, reference projects, and ideas evaluated without copying implementation code |
| [Disclosure Policy](DISCLOSURE_POLICY.md) | Case-by-case publication review |

## Public educational materials

The repository also currently contains a separate offline CSV example in `demo/` and its tests in `tests/`. These are independently written, synthetic-data coursework examples. They illustrate reusable analysis ideas but are not copies of, or substitutes for, the private trading engine.


## Sprint 2 — public implementation (November 30, 2026)

The KSU repository now includes executable broker-independent Python market analysis **and full-history OHLCV integrity validation** with synthetic tests. The private engine integrates the OHLCV gate before indicator calculations; the developer reported a subsequent **25/25 PASS offline regression**, **15/15 private OHLCV unit tests**, **11/11 private Balanced V1 policy unit tests** and **24/24 synthetic indicator parity comparisons**. Balanced numerical scoring is a separate **policy evaluator not yet wired into the private scanner** because session/feed-aware measurements remain to be developed. See [Sprint 2](SPRINT_2.md), [Test Results](TEST_RESULTS.md) and [Architecture](docs/ARCHITECTURE_OVERVIEW.md). Public demos do not use a live broker.

Try the reproducible offline demo:

```powershell
python -m unittest discover -s tests -v
python -m demo.analyze_market demo/extended_sample_prices.csv --advanced
```

## Instructor review and privacy

A later course presentation is planned around a local **non-executing, sanitized demonstration of the actual private agent**. Whether private source review or other deliverables are required must be confirmed with the instructor.

This public repository belongs to the `ksu-is` organization. The working application remains in a separate private environment **primarily to protect brokerage credentials, authentication material, financial account information, transaction records, logs, and sensitive operational configuration**. Separating it from the public portfolio also supports controlled development and protects original project work. No open-source license has yet been chosen; course licensing requirements remain to be confirmed.

Every proposed disclosure is subject to [Disclosure Policy](DISCLOSURE_POLICY.md). Nothing here is investment advice or a claim of trading performance.

---

*Trader Joe's Agent — open engineering progress, with sensitive operational information kept secure.*

## Broker integration and order lifecycle

The private agent separates market analysis from broker execution. It uses explicit operator authorization, risk and state checks, a restricted Webull paper-order adapter, and tracked order states. [See the broker workflow and sanitized demonstration](docs/BROKER_WORKFLOW.md). Real end-to-end paper-broker execution remains a separate verification milestone.

## Sprint 2 final offline verification — November 30, 2026

The developer completed a final isolated regression run on the reconciled private feature branch: **25/25 approved offline scripts passed, 0 failed**, at revision `bac9e700`. An initial isolated run passed 23/25; two legacy scripts depended on initialized order state. Temporary fixtures corrected those dependencies without weakening production fail-closed behavior. Both scripts passed the targeted rerun, and the full allowlist subsequently passed. A third legacy fill-handling test was also isolated and verified.

Separate developer-local verification on November 30 included 15/15 historical OHLCV unit tests, 11/11 Balanced V1 policy unit tests, 8/8 workflow failure-injection tests, seven startup scenarios, and 4/4 reconciliation contract tests. These are different kinds of evidence, recorded at their respective tested revisions. The public educational suite separately passed **42/42 unit tests in 0.047 seconds**, at public revision `3261c94`, using unittest discovery. This is developer-provided terminal evidence, not independent CI.

The reconciled private feature branch was published and was zero commits behind private main. The final release merge remains unconfirmed. Session/feed-aware quality measurements, numeric quality enforcement in the scanner, broader import-time client isolation, and the sanitized coursework demonstration remain open. Real paper-broker lifecycle verification is separate. No profitability, live-money readiness, independent CI certification or coverage percentage is claimed.

## End-of-day Sprint 2 closeout — November 30, 2026

The offline milestone is documented in [Sprint 2 closeout](SPRINT_2_CLOSEOUT.md). Experimental scanner policy wiring is committed separately, but tests and a production measurement provider remain outstanding. A read-only market discovery experiment and operational recovery review informed the [Sprint 3 plan](SPRINT_3.md) and [security engineering reflection](SECURITY_ENGINEERING_REFLECTION.md). The private release merge and operational readiness are not complete.
