# Trader Joe's Agent — Engineering Roadmap

**Updated:** November 30, 2026 (Eastern time)  
**Project:** Privately developed Python trading agent; public engineering and coursework portfolio  
**Owner:** Solo student developer

This roadmap shows **where the project stands, what we will verify next, and what evidence closes each milestone**. For the reasons behind the choices, see the [Decision Log](DECISION_LOG.md); for problems solved, see [Engineering Achievements](ENGINEERING_ACHIEVEMENTS.md).

## Read this first: status guide

| Marker | Meaning |
| --- | --- |
| ✅ **Implemented** | Functionality or documentation exists. This does **not** mean fully validated. |
| 🧪 **Testing** | Implemented or partially exercised; additional current verification remains. |
| ⬜ **Next** | Concrete outstanding work with an identifiable completion condition. |
| 🕓 **Later** | Planned after prerequisite work or course milestones. |
| 💡 **Optional** | An enhancement, not required for the current semester's core agent. |

**Current emphasis:** Establish a measured regression baseline, close known caller-level and failure-path gaps, then conduct repeatable supervised paper-environment checks. The agent is **not claimed to be production-ready or approved for live-money execution**.

## At a glance

| Workstream | Status today | Immediate goal |
| --- | --- | --- |
| Market analysis and candidate discovery | ✅ Implemented; broader validation outstanding | Test representative data and analysis edge cases |
| Portfolio-aware sizing and risk controls | ✅ Implemented; 🧪 verification ongoing | Confirm expected outcomes across realistic and abnormal inputs |
| Deliberate operator authorization | ✅ Implemented; 🧪 selected tests passed historically | Include in current regression baseline |
| Mandatory startup integrity gate | ✅ Implemented; seven standalone scenarios passed | Broader runtime readiness and integration verification |
| Persistence, duplicate guards, recovery | ✅ Implemented; 🧪 selected tests passed historically | Test additional interrupted and failed-write cases |
| Webull account / portfolio connectivity | ✅ Implemented integration work | Distinguish connectivity from order-lifecycle validation |
| Controlled Webull paper workflows | 🧪 Integration developed; lifecycle validation incomplete | Capture real paper-environment observations |
| Private regression inventory | ✅ 29 Python test modules recorded | Run and log a complete current baseline |
| Public coursework portfolio | ✅ Established in `ksu-is` | Confirm remaining instructor requirements |
| Chimp Office | 💡 Concept documented; Phaser 4 starter package exists | Optional prototype after core priorities |

The **29 modules** were developed and exercised over multiple stages; many were run repeatedly following code changes and passed historically. A **25/25 approved offline baseline was recorded November 17**; subsequent changes need their own recorded run. See [Testing Evidence](TEST_RESULTS.md).

---

## 1. Completed foundations — October 7–15, 2026

These milestones represent **implementation history**, not proof of comprehensive validation.

| Status | Milestone | Evidence or qualification |
| --- | --- | --- |
| ✅ | Python foundation, market analysis, and candidate discovery | Early private Git history |
| ✅ | Portfolio and cash-aware risk considerations | Private implementation and development history |
| ✅ | Fractional position sizing and explainable limiting factors | Current private risk-management code reviewed |
| ✅ | Separate analytical recommendations and risk-based sizing | Early design discussion and subsequent implementation |
| ✅ | Account/state handling, journaling, and early safeguards | October 13 private commits |
| ✅ | Webull account integration and paper-integration groundwork | October 13–15 private commits |
| ✅ | Alpaca/IEX market-data direction during development | October 15 commit and developer-confirmed cost rationale |

**Why these decisions matter:** Read [Decision Log](DECISION_LOG.md) for the reasoning behind responsibility separation, risk explainability, and postponing paid market-data subscriptions.

## 2. Reliability engineering — October 20–November 16

| Status | Milestone | Evidence or qualification |
| --- | --- | --- |
| ✅ | Deliberate session authorization and observation mode | October 20 private commit |
| ✅ | Stronger persistent-state and duplicate-operation protections | October 26 private commit |
| ✅ | Offline interruption, timeout, and cross-process recovery tests added | October 26 private commit |
| ✅ | Reconciliation control-flow defect corrected | November 16 local / November 17 UTC private commit |
| ✅ | Selected test harnesses isolated and updated | November 16 local / November 17 UTC commits |
| 🧪 | Three selected suites reported passing after maintenance | Developer-reported offline results; not the full suite |
| ⬜ | Dedicated reconciliation *main-caller* regression | Record results for empty, matching, and mismatching scenarios |
| ⬜ | Broader failed-write and journaling recovery tests | Record injected fault, expected result, and actual result |
| ⬜ | Planned-versus-recorded outcome checks | Record discrepancies and their resolution |

**What changed:** The project increasingly focused on uncertain outcomes, restarts, and safe behavior under failure—not merely adding trading features. [Engineering case studies](ENGINEERING_ACHIEVEMENTS.md).

## 3. Immediate next milestones — evidence first

These are the **highest-priority technical items**, in suggested sequence. Use the small checklist below to track the immediate action; retain findings in the [Test Results](TEST_RESULTS.md) document.

- [x] **T1 — Current regression baseline (approved offline scope):** Run all applicable private test modules in an isolated, non-executing environment. Record date, test runner, passed/failed/skipped totals, and which cases were not run.
- [x] **T2 — Classify and address failures:** Separate legitimate regressions from outdated test expectations or environmental issues. Preserve meaningful assertions; rerun affected tests.
- [ ] **T3 — Reconciliation caller regression:** Test the corrected main calling path across empty, matching, and mismatching outcomes; record observed results.
- [ ] **T4 — Persistence and audit failure injection:** Exercise selected interrupted writes, state recovery, and journal-write failures without real broker submission.
- [ ] **T5 — Paper integration evidence:** After offline checks, conduct deliberately authorized, controlled paper scenarios and document actual acknowledgement, recorded state, restart/reconciliation behavior, and unresolved outcomes.
- [ ] **T6 — Repeatability:** Repeat critical paper checks across sessions and record whether results agree.
- [ ] **T7 — Startup integrity gate design and verification (proposed):** After establishing the current regression baseline, define and implement non-destructive startup checks that must pass before a session is eligible for explicit authorization. Verify failed, unavailable, stale, and inconsistent outcomes block execution; verify that passing checks never auto-arm the agent. Record current-runtime evidence separately from full regression results.

**Completion rule:** A box is checked only once its described result is actually recorded. A passing mock test is not a paper-broker result; a paper-broker result is not live-money readiness.

## Proposed startup integrity gate — design and acceptance criteria

**Historical design criteria:** Initial gate now implemented and separately tested; broader criteria remain open. The intent is to establish verified operational readiness before an already supervised session can become eligible for activation. This is not a guarantee of perfect operation and does not replace ongoing runtime safeguards.

- Startup must begin without execution authority. A completed preflight must **never automatically arm** the application.
- Preflight should verify required configuration and dependencies, usable storage and audit facilities, coherent persisted state, unresolved-operation status, and required read-only external readiness, as appropriate to the selected mode.
- Checks must be non-destructive or isolated. No orders, live-account modifications, or fault-injection tests against operational state may occur during routine startup.
- Critical failures, unavailable required checks, and ambiguous outcomes must block execution. Safe observation may remain possible only where its own prerequisites hold.
- A passing result must be scoped to the current process/configuration/state and invalidated after restart or material changes before authorization; continuous runtime guards still apply afterward.
- Validation should exercise both passing and intentionally failing preflight scenarios, including confirmation that execution stays blocked and that an earlier PASS cannot be reused incorrectly.
- The full regression suite remains an **offline development/release check**, not a destructive test workload run on every ordinary startup.

**Completion evidence:** Document a reviewed checklist, test results for allow/block scenarios, preservation of manual authorization, and a verified startup report showing outcomes without exposing sensitive operational data.

## 4. Controlled paper-validation checkpoints

| Stage | What to demonstrate | Close when |
| --- | --- | --- |
| A — Preflight | Correct startup mode, safety restrictions, state known or explicitly unresolved | Evidence recorded for allowed and blocked cases |
| B — Request lifecycle | Controlled submission, acknowledgement handling, and corresponding persisted state | Expected vs. observed results documented |
| C — Adverse scenarios | Timeouts, rejected/cancelled or uncertain states, partial outcomes where supported | No unexamined ambiguity; results documented |
| D — Restart consistency | Application restart and subsequent reconciliation | Recorded and external observations evaluated |
| E — Repeat sessions | Same essential checks across separate sessions | Repeatability findings and remaining gaps recorded |

All stages are **pending completion as a documented paper-validation program**. Some related behavior has been exercised in offline/mock tests; that is different evidence.

## 5. Coursework and Sprint 1 — near-term

**Course deadline:** User recalls **November 19, 2026**; **confirm on D2L** before treating it as official. The earlier November 16–29 window was only an illustrative engineering sprint, **not** a verified course deadline.

| Status | Coursework item | What closes it |
| --- | --- | --- |
| ✅ | Public portfolio under `ksu-is` | Repository accessible under the organization |
| ✅ | README, status, history, testing, disclosure documentation | Published documents in the public repository |
| ✅ | Engineering achievements, decisions, and research narrative | Public case studies and decision record |
| ✅ | Sprint 1 retrospective **draft** | Working document exists; not yet submitted |
| ⬜ | Verify Teams idea entry / Go designation | Confirm directly in course materials |
| ⬜ | Confirm Dream Idea submission and team expectations | Instructor/course record checked |
| ⬜ | Verify license and required reference-project clone/evaluation | Requirements checked; research steps recorded |
| ⬜ | Confirm private-code demonstration expectations | Instructor approval of review format |
| ⬜ | Finalize and submit Sprint 1 progress review | Reflect actual sprint accomplishments and submit by confirmed deadline |

**For this course submission:** use [Sprint 1 progress](SPRINT_1.md) and the [retrospective draft](SPRINT_1_RETROSPECTIVE.md). Do not mark a submission complete until it is confirmed.

## 6. Semester demonstration — planned

| Status | Deliverable | Completion condition |
| --- | --- | --- |
| 🕓 | Agree on instructor review format | Requirements and permitted demo scope confirmed |
| 🕓 | Prepare local, non-executing demonstration | Verified application behavior shown without execution |
| 🕓 | Demonstrate selected regression evidence | Results match documented test runs |
| 🕓 | Explain engineering tradeoffs and defect resolution | Draw from achievements and decision history |
| 🕓 | Finish course report and required submissions | Confirmation of completed deliverables |

## 7. After the core work — deferred and optional

| Status | Idea | Revisit when |
| --- | --- | --- |
| 🕓 | More comprehensive paid market data | Core reliability proven and a measured data need justifies cost |
| 🕓 | Broader analytical and scenario coverage | Regression baseline and core validation are stable |
| 🕓 | Options or short-selling support | Instrument-specific rules and a separate verification plan exist |
| 🕓 | Longer-duration paper observation | Initial controlled lifecycle checks are repeatable |
| 💡 | Phaser 4 Chimp Office prototype | Core testing priorities permit time for an entertaining visual companion |
| 💡 | Additional AI-assisted analysis/review | Boundaries and human oversight remain clear |

The Chimp Office's visual concept is already [documented](docs/CHIMP_OFFICE_CONCEPT.md); a playable office is not yet implemented.

---

## Keeping this roadmap accurate

When work changes, update **the status, the evidence, and the remaining gap** together. Use the [Test Results](TEST_RESULTS.md) page for actual run totals, the [Decision Log](DECISION_LOG.md) for rationale, and [Engineering Achievements](ENGINEERING_ACHIEVEMENTS.md) for the problems and solutions. General publication boundaries remain in the [README](README.md) and [Disclosure Policy](DISCLOSURE_POLICY.md).

**Related:** [Development Status](DEVELOPMENT_STATUS.md) · [Development History](DEVELOPMENT_HISTORY.md) · [Research](RESEARCH.md) · [Sprint 1](SPRINT_1.md).


## Sprint 2 update — November 30, 2026

This update supplements the historical roadmap above. It concerns the public synthetic-data demo, **not** broker-integrated execution.

- [x] **DONE:** Implement basic public indicators, returns, volatility, and rule-based trend classification.
- [x] **DONE:** Implement public RSI, MACD, EMA, and Bollinger Bands with regression tests; developer reports local suite passed.
- [x] **DONE (review only):** Compare public calculations and private `Indicators.py`/market-data safeguards; identify gaps without replacing mature private code.
- [x] **DONE:** Record public suite result: 42/42 tests passed in 0.047 seconds on November 30.
- [x] **DONE:** Prototype reusable historical OHLCV integrity validation, including ordering, duplicates, finite values, and timestamp cases.
- [x] **DONE:** Add private flat-RSI parity correction and synthetic comparison checks (24/24 previously reported).
- [ ] **LATER:** Supervised, sanitized live course demonstration; paper-broker lifecycle still requires separate confirmation.

See [Sprint 2](SPRINT_2.md) and [Architecture](docs/ARCHITECTURE_OVERVIEW.md).


## Sprint 2 evidence refresh — November 30, 2026 (supersedes earlier proposed statuses)

The earlier roadmap entries above preserve planning history. Current private feature-branch and public implementation status:

- [x] Implement public synthetic OHLCV history validator and unit tests; private validator checks raw history ahead of indicators in trading workflow, scanner and position review.
- [x] Correct private flat-series RSI to neutral 50 and record developer-reported 24/24 synthetic comparison cases.
- [x] Restore the approved offline runner; record 25/25 passing scripts on November 30 **after** OHLCV integration (private revision `76efc25`).
- [x] Implement private startup-integrity checks and separately test fail-closed conditions; these do not auto-authorize execution.
- [x] Implement and developer-test the private **Balanced V1 policy evaluator** (11/11 unit tests), distinct from raw integrity and candidate scoring.
- [ ] Design verified market-session/feed-aware inputs for all five quality factors and integrate measured Balanced V1 eligibility into scanner only after tests justify it.
- [ ] Complete Sprint 2 documentation and exact public test-count evidence; review public/private disclosure and branch merge readiness.
- [x] Add isolated function-level OHLCV failure-injection checks before indicators/scoring/account access (8/8 passed).
- [ ] Create a sanitized, non-executing Sprint 2 synthetic-data course demonstration.
- [ ] Verify real paper-broker submissions and reconciliation separately; **not covered** by offline pass counts.

See [Sprint 2](SPRINT_2.md) and [Test Results](TEST_RESULTS.md). These updates do not claim profitability, production readiness, full coverage or completed course submission.

## Sprint 2 final offline verification — November 30, 2026

The developer completed a final isolated regression run on the reconciled private feature branch: **25/25 approved offline scripts passed, 0 failed**, at revision `bac9e700`. An initial isolated run passed 23/25; two legacy scripts depended on initialized order state. Temporary fixtures corrected those dependencies without weakening production fail-closed behavior. Both scripts passed the targeted rerun, and the full allowlist subsequently passed. A third legacy fill-handling test was also isolated and verified.

Separate developer-local verification on November 30 included 15/15 historical OHLCV unit tests, 11/11 Balanced V1 policy unit tests, 8/8 workflow failure-injection tests, seven startup scenarios, and 4/4 reconciliation contract tests. These are different kinds of evidence, recorded at their respective tested revisions. The public educational suite separately passed **42/42 unit tests in 0.047 seconds**, at public revision `3261c94`, using unittest discovery. This is developer-provided terminal evidence, not independent CI.

The reconciled private feature branch was published and was zero commits behind private main. The final release merge remains unconfirmed. Session/feed-aware quality measurements, numeric quality enforcement in the scanner, broader import-time client isolation, and the sanitized coursework demonstration remain open. Real paper-broker lifecycle verification is separate. No profitability, live-money readiness, independent CI certification or coverage percentage is claimed.

## End-of-day Sprint 2 closeout — November 30, 2026

The offline milestone is documented in [Sprint 2 closeout](SPRINT_2_CLOSEOUT.md). Experimental scanner policy wiring is committed separately, but tests and a production measurement provider remain outstanding. A read-only market discovery experiment and operational recovery review informed the [Sprint 3 plan](SPRINT_3.md) and [security engineering reflection](SECURITY_ENGINEERING_REFLECTION.md). The private release merge and operational readiness are not complete.
