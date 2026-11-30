# Sprint 2 — Retrospective

**Project:** Trader Joe's Agent  
**Evidence snapshot:** November 30, 2026 (Eastern time)  
**Sprint dates:** Confirm against the instructor's calendar.  
**Status:** Engineering retrospective; offline verification complete within the tested scope. Private release merge and course submission are not confirmed.

## Sprint focus

Sprint 1 established the agent's foundations and identified reliability as a priority. Sprint 2 turned that priority into concrete checks: validating historical market data before analysis, comparing indicator calculations, strengthening startup and reconciliation safeguards, and demonstrating repeatable offline behavior. The public coursework repository also gained independently executable educational examples rather than relying entirely on descriptions of private work.

The most important shift was from asking whether a feature worked to asking whether the evidence was strong enough to trust its behavior under different conditions.

## What went well

- Historical OHLCV validation was integrated before private indicator calculations in the trading workflow, scanner and position review. Invalid historical observations are rejected rather than treated as usable input.
- Synthetic comparisons revealed a flat-price RSI discrepancy; correcting the private calculation brought it into agreement with the neutral result expected by the public implementation.
- The Balanced V1 quality-policy evaluator was implemented and tested separately from the raw integrity gate and candidate scoring. Scanner enforcement was deliberately deferred until credible session- and feed-aware measurements exist.
- A non-destructive local startup integrity gate and order/position reconciliation contract tests strengthened the handling of missing or inconsistent state. A successful startup check does not authorize execution.
- A separate verification worktree exposed hidden dependencies in legacy tests. Temporary fixtures were corrected without weakening production safeguards, and the final reconciled revision passed the full approved offline regression suite.
- The public educational suite passed all 42 unit tests, giving the coursework portfolio reproducible evidence independent of the private trading engine.

## What did not go as planned

### 1. A green test suite was not sufficient evidence

The initial operational-directory regression run passed all 25 approved scripts. However, code review identified a legacy fill-handling test that could modify operational state. The test was isolated before a new verification worktree was prepared. In that separate worktree, the full suite then passed only 23 of 25 scripts.

The two failing tests depended on an existing order-state file. The production application correctly blocked the operation when that file was absent. The problem was not the safety check: the test environment had failed to provide its own prerequisite.

Both tests were changed to construct temporary persistence fixtures. The targeted rerun passed 2/2, and the complete approved suite passed 25/25 at reconciled revision `bac9e700`. The developer confirmed that revision was published to the private feature branch.

**Lesson:** Passing tests in a familiar environment can conceal dependencies. Test fixtures should be explicit, temporary and independent of normal operational state. A failing test can be evidence that a production safeguard works correctly.

### 2. More detailed data-quality scoring required additional groundwork

The quality-policy design introduced a distinction between valid data and data that is sufficiently representative for analysis. A numerical score is only meaningful if its inputs can be measured reliably. Exchange sessions, closures, feed delays and coverage complicate those measurements.

Rather than enforce unverified quality percentages in the scanner, the policy was kept independently testable. This reduced immediate feature scope but preserved the integrity of the design.

**Lesson:** Completing a policy evaluator is not the same as completing its input measurements or integration. Deferring enforcement is preferable to presenting invented precision.

### 3. Repository integration and documentation took more effort than expected

The private feature branch needed reconciliation with main, including a conflict involving runtime-file ignore rules. The reviewed protection rules were retained, and the reconciled code was retested before publication.

The public documentation also contained outdated proposed statuses and historical test counts. Direct public repository updates were blocked by the integration's write permissions. An initial local updater used an outdated document baseline and correctly stopped; a revised package was applied successfully to twelve documentation files and the developer reported pushing the update.

**Lesson:** Documentation and release tooling are part of engineering quality. Updates should be based on the actual repository revision, validated before writing, reviewed as diffs, and published through authorized access. Packaging and invocation instructions should be tested together.

## Evidence and interpretation

| Verification area | Reported result |
| --- | --- |
| Public educational unit suite | 42/42 PASS (0.047 seconds) |
| Private historical OHLCV unit tests | 15/15 PASS |
| Private Balanced V1 policy unit tests | 11/11 PASS |
| Synthetic indicator comparisons | 24/24 PASS |
| Private OHLCV workflow failure-injection tests | 8/8 PASS |
| Startup integrity scenarios | 7/7 PASS |
| Reconciliation contract tests | 4/4 PASS |
| Initial isolated private regression | 23/25 scripts PASS |
| Targeted fixture repair rerun | 2/2 scripts PASS |
| Final isolated private regression | 25/25 scripts PASS; 0 FAIL |

These are developer-reported local results at their respective tested revisions. They count different things (unit methods, scenarios, comparisons and scripts) and must not be combined into one coverage statistic. The final private offline run does not verify an actual broker submission or acknowledgment. See [Test Results](TEST_RESULTS.md) for the evidence record.

## What to continue, stop and start

| Continue | Stop | Start |
| --- | --- | --- |
| Research-driven what-if analysis and explicit safety boundaries | Treating a green run in an operational directory as sufficient release evidence | Verify regressions in a separate, disposable environment early in each sprint |
| Synthetic fixtures, failure injection and explicit evidence records | Assuming implemented components are fully integrated or validated | Record exact tested revisions and report identifiers as each run completes |
| Conservative handling of missing and uncertain state | Allowing documentation to lag behind implementation | Update public status and decision records alongside milestones |
| Keeping public educational code separate from sensitive operations | Expanding broker-facing features before prerequisites are verified | Review import-time side effects and fixture isolation as standard release checks |

## Remaining gaps and limitations

The initial startup gate is not a comprehensive runtime-readiness certification. Deeper state-schema checks, broader import-time client isolation and partial-fill exposure accounting remain areas for further work. The separate quality policy is not yet enforced by the scanner. Real paper-broker lifecycle validation, credential-security follow-up and operational-state recovery review remain separate prerequisites before broker activity. The final private release merge has not been confirmed in this retrospective.

The public test suite demonstrates the educational implementation, not the complete operational agent. The Chimp Office remains an optional concept rather than a finished interface.

## Priorities for Sprint 3

1. Complete and verify the private release integration; preserve the tested Sprint 2 baseline and its evidence.
2. Make clean-environment regression verification routine. Review remaining test fixtures and import-time dependencies before extending the approved suite.
3. Develop trustworthy session- and feed-aware quality measurements using synthetic cases that include closures, gaps and delayed observations. Integrate the policy only after the measurements are justified and tested.
4. Strengthen state-schema validation, reconciliation and exposure accounting, with targeted tests for incomplete and contradictory information.
5. Prepare a sanitized, non-executing coursework demonstration that shows both successful analysis and intentional rejection of invalid data or unsafe state.
6. Review credential security and operational state before any separately authorized paper-broker lifecycle exercise. Record actual external outcomes distinctly from simulations.
7. Confirm instructor deliverables, licensing requirements and the official sprint reporting period; keep the public roadmap and evidence records current.

## Closing reflection

Sprint 2 was valuable because it challenged the assumption that passing tests automatically establish reliability. The separate worktree turned hidden environmental dependencies into observable failures, and repairing the test fixtures rather than weakening the application preserved the original safety intent. The project now has stronger offline evidence, clearer boundaries between analysis and authorization, and a public implementation that can be tested independently. The next sprint should build on those foundations rather than mistake them for production readiness.

**Related:** [Sprint 1 Retrospective](SPRINT_1_RETROSPECTIVE.md) · [Sprint 2](SPRINT_2.md) · [Decision Log](DECISION_LOG.md) · [Engineering Achievements](ENGINEERING_ACHIEVEMENTS.md) · [Test Results](TEST_RESULTS.md) · [Roadmap](projectroadmap.md)

## End-of-day Sprint 2 closeout — November 30, 2026

The offline milestone is documented in [Sprint 2 closeout](SPRINT_2_CLOSEOUT.md). Experimental scanner policy wiring is committed separately, but tests and a production measurement provider remain outstanding. A read-only market discovery experiment and operational recovery review informed the [Sprint 3 plan](SPRINT_3.md) and [security engineering reflection](SECURITY_ENGINEERING_REFLECTION.md). The private release merge and operational readiness are not complete.
