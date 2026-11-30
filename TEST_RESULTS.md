# Trader Joe's Agent — Testing and Regression Evidence

**Snapshot:** November 30, 2026 (Eastern time); historical results retained
**Evidence:** Developer-supplied local terminal output and summary counts from the private offline runner; private source review. These results were not executed by the public repository's CI.

## Baseline 4 — Complete approved offline allowlist

| Measure | Observed result |
| --- | --- |
| Approved offline regression scripts selected | **25** |
| Passed | **25** |
| Failed | **0** |
| Runner exit code | **0** |
| Private Git revision tested | `53c30cf3ebc796194b629290b4634c3456052853` |
| Local run date | November 17, 2026 (Eastern) |
| Evidence captured | Per-script logs, summary CSV, summary JSON, Git branch/revision metadata |
| Real paper-broker integration scripts excluded | **4** |

The developer ran the complete 25-script allowlist together using a new permanent runner. It checks subprocess exit codes and expected success markers, flags explicit failure output, applies per-script timeouts, and creates timestamped reports. The developer's terminal output showed **25/25 PASS** with a final exit code of **0**.

**Interpretation:** This demonstrates successful execution of the *selected offline tests at the recorded revision*. It is not a coverage percentage, independent CI certification, proof of real broker submissions, or a claim that every possible scenario was checked.

## Engineering changes behind this result

- Two older tests were adjusted to match the current execution-permission interface and protected order-state transitions; test assertions now fail appropriately when expected outcomes do not occur.
- Six additional scenario-focused scripts were adapted for the offline suite: authorization input, fill handling, order journaling, order-lifecycle persistence, mock paper submission guards, and acknowledgment/persistence checks.
- Test state was redirected to temporary files and databases where appropriate, rather than modifying normal operational state.
- A missing temporary order-state file initially caused a restart-recovery scenario to fail. The test fixture was corrected to initialize the *temporary* order ledger while keeping production's missing-state fail-closed behavior unchanged; the rerun passed.
- Four real Webull paper-environment scripts stay outside the offline runner and require separate controlled execution.

## Scope of the 25 approved offline scripts

The suite exercises safety gates, simulated broker interactions, order identity, allowed and blocked transitions, duplicate prevention, uncertain acknowledgments, timeouts, persistence, reconciliation, selected restart behavior, journal integrity, fill handling, and operator authorization. Some scripts cover multiple scenarios; **25 counts scripts, not individual cases**.

One recovery script validates persisted lifecycle changes within the test process; a separate regression exercises recovery across a fresh Python process. These are distinct kinds of evidence.

## Real paper integration remains pending

Developer-reported paper-environment testing has reached **pre-submission** behavior, but no actual Webull paper-order submission and broker-confirmed acknowledgment were established by this Baseline 4 run. Real-broker order lookup, submission, cancellation, and end-to-end reconciliation remain separate integration work. At the time of this historical baseline, the startup gate was planned; it is now implemented and separately tested.

## Remaining verification goals

- [ ] Preserve a clean, reviewed private branch and merge the validated offline scenario work.
- [x] Verify reconciliation contracts (4/4); full main-caller coverage remains separate.
- [x] Implement and separately verify a fail-closed startup integrity check (seven scenarios).
- [ ] Record an explicitly authorized first real paper-order submission, acknowledgment, persistent state, and reconciliation.
- [ ] Continue fault injection and measure test coverage separately if needed.

## Historical note

Earlier November 16 documentation listed 29 private test modules and only three recently reported passing suites. That was an earlier snapshot, **superseded for the 25-script offline allowlist by the November 17 Baseline 4 result**. The historical inventory was 29 modules; additional suites have since been added, with the four real broker scripts excluded from offline runs.

The separate public CSV coursework exercise previously passed 6/6 local unit tests. It is not part of this private trading-agent baseline.

**Reporting principle:** A pass in a simulated offline scenario does not establish a successful real broker transaction. The public report summarizes outcomes without publishing source code, local operational logs, financial-account data, or configuration values.


## Public KSU analysis suite — November 30, 2026

The developer reports the public `python -m unittest discover -s tests -v` suite passed after installing the advanced-indicator upgrade. The exact total from that local run has not been preserved in this report; obtain the final `Ran N tests` line before recording a count. The successful public run is separate from the **25/25 private offline scripts recorded November 17**.

Reproduce locally: `python -m unittest discover -s tests -v`; then `python -m demo.analyze_market demo/extended_sample_prices.csv --advanced`. This exercises synthetic data only and does not verify broker orders.


## November 30, 2026 — Sprint 2 verified historical data gate

The developer provided terminal output from the recovered private offline runner after historical OHLCV validation was integrated before private indicator computation. **25/25 approved offline scripts passed; 0 failed**, at private Git revision `76efc25b7102fa4c2fdd3b6f91cb5e7df26e154f`. The recorded report directory was timestamped `20261130T194627_280190Z`. The original November 17 baseline above is retained as a separate historical run.

Additional independently reported checks: **15/15** private historical OHLCV unit tests, **11/11** private Balanced V1 policy unit tests, and **24/24** synthetic public/private indicator parity comparisons passed. These are different categories (scripts, unit methods and comparisons); do not sum them as if they were a single test-coverage metric. The private Balanced V1 numeric quality policy is implemented but not yet wired to scanner eligibility.

The public unit suite subsequently passed 42/42 tests in 0.047 seconds on November 30 at public revision `3261c94`. The real broker-connected paper-order lifecycle remains unverified by these offline tests. The reports/logs and private source code were not published.

## Sprint 2 final offline verification — November 30, 2026

The developer completed a final isolated regression run on the reconciled private feature branch: **25/25 approved offline scripts passed, 0 failed**, at revision `bac9e700`. An initial isolated run passed 23/25; two legacy scripts depended on initialized order state. Temporary fixtures corrected those dependencies without weakening production fail-closed behavior. Both scripts passed the targeted rerun, and the full allowlist subsequently passed. A third legacy fill-handling test was also isolated and verified.

Separate developer-local verification on November 30 included 15/15 historical OHLCV unit tests, 11/11 Balanced V1 policy unit tests, 8/8 workflow failure-injection tests, seven startup scenarios, and 4/4 reconciliation contract tests. These are different kinds of evidence, recorded at their respective tested revisions. The public educational suite separately passed **42/42 unit tests in 0.047 seconds**, at public revision `3261c94`, using unittest discovery. This is developer-provided terminal evidence, not independent CI.

The reconciled private feature branch was published and was zero commits behind private main. The final release merge remains unconfirmed. Session/feed-aware quality measurements, numeric quality enforcement in the scanner, broader import-time client isolation, and the sanitized coursework demonstration remain open. Real paper-broker lifecycle verification is separate. No profitability, live-money readiness, independent CI certification or coverage percentage is claimed.

Final report run ID: `20261130T213729_045707Z`. The final tracked worktree was clean. Raw logs remain private.
