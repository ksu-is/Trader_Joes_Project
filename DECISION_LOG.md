# Engineering Decision Log — Trader Joe's Agent

**Working record | Reviewed November 30, 2026 (Eastern time)**

The project has developed through research, discussion, engineering tradeoffs, and repeated *what-if* questions. This log captures the reasoning behind selected directions, including options postponed or rejected. A rejected option is not necessarily a bad approach; it may simply be premature for the current development stage.

**Evidence labels:** **Commit-backed** means the private Git history records the implementation or change; **developer-confirmed** means the developer has clarified the decision in project discussions; **planned** means it has not been delivered or validated. The alternatives describe design choices considered or reasonably contrasted during development, rather than claiming a formal written evaluation occurred in every case.

## Decision 01 — Validate reliability before paying for richer market data

**Status:** Current development choice; future upgrade open. **Evidence:** Developer-confirmed rationale; October 15 private commit notes IEX as the continuing market-data source.

**Problem.** The initial discussions explored obtaining both account information and real-time market observations through Webull. The developer identified the additional OpenAPI market-data subscription as a particular cost concern. Broader data coverage might be useful, but paying more would not prove that the application could process information reliably, maintain state, recover from failures, or operate safely.

**Chosen approach.** Continue development with Alpaca's accessible free IEX feed while validating the application and its controlled paper environment.

**Alternative.** Upgrade sooner to a more comprehensive paid market-data feed. The specific eventual provider and plan have not been verified for this log.

**Why.** Prove the foundation before paying for more expensive inputs. The resulting distinction between an account/broker integration and a separate market-data source also avoids making a single vendor the only option. This was a deliberate sequencing decision, not a claim that richer data lacks value.

**Revisit when.** A documented testing baseline and more reliable paper-integration evidence exist, and a specific data limitation justifies the expense.

## Decision 02 — Make authorization explicit for each session

**Status:** Implemented; further integrated verification planned. **Evidence:** Private commit dated October 20, 2026.

**Problem.** Early discussions proposed an explicit configuration-based trading switch and a separate human approval requirement. As the application grew, the remaining concern became whether a fresh launch or restart might implicitly retain consequential permission.

**Chosen approach.** Default to non-executing observation and require deliberate authorization for an armed paper session.

**Contrasting approach.** Automatically resume the last armed state or depend primarily on persistent configuration.

**Why.** Operator intent should be explicit at the start of a session. Useful analysis can continue without equating observation with permission to submit operations.

**Revisit when.** Evaluating usability improvements, without weakening the authorization boundary.

## Decision 03 — Treat an uncertain response as unresolved, not failed

**Status:** Safeguards implemented and historically tested offline; wider verification pending. **Evidence:** October 26 private commit.

**Problem.** Network timeouts and incomplete acknowledgments may obscure whether a requested operation happened.

**Chosen approach.** Preserve unresolved status, improve persistence, and prevent conflicting or duplicate follow-up actions while the outcome remains uncertain.

**Contrasting approach.** Immediately retry whenever a successful response is missing.

**Why.** No response is not proof that no operation occurred. Repeating a request can create a second unintended action.

**Revisit when.** Strengthening recovery using additional fault-injection and controlled paper-environment evidence.

## Decision 04 — Test recovery across process boundaries

**Status:** Implemented test work; historically passing simulated results reported. **Evidence:** October 26 private commit.

**Problem.** In-memory tests alone cannot establish what survives when the original Python process ends.

**Chosen approach.** Add scenarios involving separate Python processes and isolated persistent state.

**Contrasting approach.** Depend exclusively on same-process mocks.

**Why.** Process restarts expose different persistence and recovery failure conditions.

**Revisit when.** Extending failure injection to storage writes, records, and realistic paper integration.

## Decision 05 — Keep regression tests aligned with the evolving application

**Status:** Maintenance completed; current approved offline baseline verified in a separate worktree. **Evidence:** November 16 private commits and developer-confirmed repeated historical test runs.

**Problem.** The main workflow and state handling changed substantially, leaving some earlier test expectations outdated and creating a need for stricter isolation.

**Chosen approach.** Update test harnesses and isolation, correct the identified reconciliation defect, and plan an end-to-end regression baseline against the present version.

**Contrasting approach.** Assume older passes establish current correctness or weaken assertions merely to obtain green results.

**Why.** The value of regression testing comes from meaningful, repeatable checks, not the appearance of a pass.

**Revisit when.** The current suite has been run and failures classified by cause.

## Decision 06 — Prioritize paper validation before live-money execution

**Status:** Current development priority. **Evidence:** Private paper-integration commits and developer discussion.

**Problem.** Connectivity and functional code do not prove readiness for financially consequential execution.

**Chosen approach.** Validate through supervised, controlled paper workflows and conservative safeguards before contemplating broader use.

**Contrasting approach.** Move directly from an implemented integration to live-money operation.

**Why.** Reliability must be demonstrated under both expected and abnormal conditions.

**Important distinction.** The developer reports connectivity to a real Webull portfolio; that is distinct from paper-order integration and does not establish live-money order execution or readiness.

## Decision 07 — Keep the Chimp Office optional and informational

**Status:** Concept with initial Phaser 4 project setup; playable interface not yet implemented. **Evidence:** Private Phaser setup commit and project discussions.

**Problem.** A visual companion could make system activity entertaining to watch, but it should not distract from core verification or acquire operational authority.

**Chosen approach.** Pursue an optional, lively animated office as a future visual experience while keeping the Python agent primary.

**Contrasting approach.** Build the visualization first or let it control trading behavior.

**Why.** The office should make the project enjoyable to observe without becoming a dependency for safe operation.

## Decision 08 — Separate trade ideas from allowable position sizing

**Status:** Adopted responsibility split; later implementation confirmed. **Evidence:** Early developer/assistant conversation and current private sizing implementation.

**Original design question.** Early analysis examples included a proposed share quantity alongside the trade idea. During debugging, responsibility for the allowed quantity became a separate concern.

**Chosen approach.** Treat the analytical proposal and the risk-permitted size as different responsibilities. The risk-management work evaluates allowable exposure using relevant account information.

**Earlier approach refined.** Letting the analyst assign the quantity as part of its recommendation.

**Why.** An appealing market idea does not determine how much capital or risk the account may take on. Keeping those decisions separate makes safeguards easier to review and test.

**Lesson.** Some early debugging work exposed a responsibility boundary, rather than merely a syntax problem.

## Decision 09 — Support fractional sizing when whole-share assumptions proved limiting

**Status:** Implemented in the private risk-sizing code. **Evidence:** Early developer/assistant conversation; reviewed private code as of November 2026.

**Problem encountered.** In an early illustrative position-sizing exercise, the allowable position value was smaller than the price of one whole share. Rounding down to whole shares produced a zero-quantity result even though a smaller position could fit the illustrative limit.

**Chosen approach.** Add fractional-quantity calculation while retaining the underlying risk and exposure constraints.

**Earlier approach refined.** Whole-share-only calculation.

**Why.** A zero-quantity answer should reflect the actual constraints, not an unnecessarily restrictive quantity representation. The broader lesson is to revisit assumptions when test cases reveal unintuitive behavior.

**Important distinction.** Calculation support does not by itself establish that every broker, instrument, or order type accepts fractional execution.

## Decision 10 — Explain why a position is limited

**Status:** Discussed early; sizing output fields confirmed in private code. **Evidence:** Early developer/assistant conversation and reviewed sizing implementation.

**Problem.** Reporting only a final approved quantity hides which risk constraint actually restricted it.

**Chosen approach.** Preserve explanatory sizing information, including the relevant limiting factor, so a result can be inspected rather than treated as an unexplained number.

**Contrasting approach.** Return only the final quantity.

**Why.** Explainable outcomes support debugging, operator understanding, and test interpretation. This concerns the clarity of a risk decision, not the publication of configured limits.

## Decision 11 — Keep recommendations distinct from permission to change protected holdings

**Status:** Early design discussion; protective permission check confirmed in private code. **Evidence:** Developer/assistant conversation and reviewed private risk-management implementation.

**Problem.** A system can identify a reason to review or exit an existing holding without having permission to alter that position automatically.

**Chosen approach.** Distinguish analytical recommendations from execution permission, including an authorization requirement for protected holdings.

**Contrasting approach.** Treat an analytical recommendation as sufficient authority to change an existing position.

**Why.** Preserving a person's control over existing holdings is a separate concern from generating useful analysis. A recommendation and an authorized action are not the same thing.

## Decision 12 — Defer options and short-selling capabilities while preserving future flexibility

**Status:** Original scope choice confirmed by developer discussion; current operational enablement not asserted here. **Evidence:** Early project conversation.

**Problem.** Additional instruments and trade directions introduce risk and operational considerations beyond an initial long-equity workflow.

**Chosen approach.** Begin with a narrower scope and keep options and short-selling capabilities disabled in the early design, while allowing the architecture to evolve if justified later.

**Alternative deferred.** Incorporate those capabilities during initial development.

**Why.** Supporting more strategies is not automatically beneficial before corresponding safeguards and verification exist. Deferring a feature can be a deliberate engineering decision rather than an omission.

## Decision 13 — Require verified startup readiness before active operation

**Status:** Initial local-state startup gate implemented and separately tested; broader readiness checks remain open. **Evidence:** Developer-confirmed design discussion, November 17, 2026.

**Problem.** Passing historical regression tests or starting the application does not prove that its current configuration, persisted state, dependencies, and required services are ready for a supervised active session. The developer wants the application to establish operational integrity *before* it is allowed to become active.

**Chosen direction.** Introduce a mandatory, non-destructive startup integrity gate. Begin unarmed, check essential local and mode-specific external prerequisites, report pass/fail/unavailable/uncertain results, and block activation on any critical failure or ambiguity. A successful check only establishes eligibility for **separate explicit operator authorization**; it never grants execution authority by itself.

**Contrasting approach.** Run the entire regression suite on every startup, including mock-based failure-injection tests, or treat an earlier all-green test run as sufficient current readiness evidence.

**Why.** Regression tests are valuable for development, but some intentionally simulate harmful conditions and should not touch operational state. Startup checks should instead inspect the real operating environment safely. Readiness evidence becomes stale after relevant state or configuration changes, so validation must be scoped and invalidated appropriately. Continuous runtime protections remain essential.

**Current evidence and limitations.** Seven standalone startup scenarios passed, including missing or corrupt local state, unresolved activity and unsafe configuration. The initial local-state gate does not automatically grant authorization. Full schema validation, broader external readiness and invalidation behavior remain future verification; the gate is not a comprehensive readiness guarantee.

## Sprint 2 decisions — November 30, 2026

The following entries record implemented choices and reasonable alternatives, not a claim that every alternative underwent a formal experiment. See [Test Results](TEST_RESULTS.md) for the dated evidence.

## Decision 14 — Reject invalid historical data before analysis

**Problem.** A valid latest candle cannot establish that the historical series used by indicators is trustworthy.

**Chosen approach.** Validate the full supplied OHLCV history before indicator calculations in the private analysis paths.

**Tradeoff and rationale.** Checking only the latest observation or silently repairing questionable bars could conceal defects. Early rejection can reduce usable data, but makes failure explicit.

**Evidence and status.** 15/15 private validation unit tests and 8/8 mocked workflow integration tests passed at their respective revisions. Public synthetic validation is independently implemented.

**Revisit when.** Session-aware freshness and coverage checks are designed and tested.

## Decision 15 — Establish indicator agreement with synthetic fixtures

**Problem.** Public and private calculations can disagree on edge cases despite using the same indicator name.

**Chosen approach.** Compare implementations with deterministic synthetic inputs and correct the private flat-series RSI result to a neutral value.

**Tradeoff and rationale.** Replacing mature private analysis wholesale would introduce unnecessary risk. Targeted parity checks expose semantic differences without requiring real account data.

**Evidence and status.** 24/24 synthetic parity comparisons were reported passing; the public comparison harness has four passing unit methods.

**Revisit when.** Additional representative series and numerical edge cases are available.

## Decision 16 — Separate raw integrity, data quality and candidate evaluation

**Problem.** Structurally valid observations may still have incomplete coverage or delayed data; attractive candidate scores cannot compensate for invalid input.

**Chosen approach.** Keep a hard integrity gate and a separate quality-policy evaluator. Defer scanner enforcement until measured, session/feed-aware inputs exist.

**Tradeoff and rationale.** Immediate threshold enforcement would offer apparent precision without reliable measurements. Deferral preserves the distinction between an implemented policy and a validated integration.

**Evidence and status.** 11/11 private policy unit tests passed. Numerical scanner eligibility is not yet enforced by this policy.

**Revisit when.** Calendar-aware measurements and missing-data behavior are verified.

## Decision 17 — Reconcile observed state without inventing missing facts

**Problem.** Order identifiers, recorded quantities and externally observed information may disagree or be unavailable.

**Chosen approach.** Strengthen reconciliation contracts and reject missing or invalid evidence rather than assuming consistency.

**Tradeoff and rationale.** Permissive fallbacks can hide discrepancies. Conservative rejection may require more operator review, but avoids treating uncertainty as success.

**Evidence and status.** Four reconciliation contract tests passed repeatedly. These are offline contracts, not full real-broker or main-caller validation.

**Revisit when.** Partial-fill exposure and broader caller-level and broker reconciliation are verified.

## Decision 18 — Challenge green tests in a separate worktree

**Problem.** The earlier 25/25 regression run could rely on files already present in the operational directory.

**Chosen approach.** Use a separate Git worktree with no operational files present at initial inspection, reconcile the feature branch with main, and rerun the approved allowlist.

**Tradeoff and rationale.** A second run costs time but provides stronger evidence than repeating tests in the same environment. A force merge or acceptance of the original green result would not resolve the hidden dependency question.

**Evidence and status.** The initial reconciled run returned 23/25; targeted corrections produced 2/2 and the final run returned 25/25. The tested feature revision was published, zero commits behind main before the evidence-only update.

**Revisit when.** Future releases change dependencies, state handling or branch integration.

## Decision 19 — Repair fixtures rather than weakening fail-closed behavior

**Problem.** Legacy submission and journal tests failed because required order state was missing; a separate fill test had also used operational paths.

**Chosen approach.** Initialize temporary test state and redirect persistence to isolated fixtures while retaining production rejection behavior and meaningful assertions.

**Tradeoff and rationale.** Creating operational files just to pass tests or allowing production to proceed on missing state would conceal the actual defect. Test isolation is the correct layer to change.

**Evidence and status.** Three legacy scripts received isolation corrections; the two failing scripts passed their targeted rerun and all 25 approved scripts then passed.

**Revisit when.** New persistence tests are added; broader side-effect isolation remains an ongoing goal.

## Decision 20 — Protect runtime files and reduce import side effects

**Problem.** Local state, logs and authentication artifacts should not be treated as normal source files; importing a module should not unnecessarily contact an account service.

**Chosen approach.** Expand runtime-file ignore rules and remove an explicit import-time account query.

**Tradeoff and rationale.** Ignore rules reduce accidental tracking but cannot remove historical exposures. Removing one query does not prove all SDK initialization is side-effect free.

**Evidence and status.** Private changes were committed and included in the verified feature branch. Broader client initialization and credential hygiene remain open.

**Revisit when.** Client construction is isolated and credential handling and historical exposure are independently reviewed.

## Decision 21 — Publish educational evidence, not operational implementation

**Problem.** Coursework needs demonstrable code and credible engineering evidence without publishing sensitive financial or operational material.

**Chosen approach.** Maintain separate synthetic public examples and sanitized private milestone summaries. Record script counts, unit-method counts and comparisons independently.

**Tradeoff and rationale.** A source mirror would expose unnecessary details; reporting only vague progress would make assessment harder. Scoped evidence balances transparency and security.

**Evidence and status.** The public suite passed 42/42 in 0.047 seconds; the private allowlist passed 25/25 separately. Neither result establishes broker execution or coverage.

**Revisit when.** Instructor requirements or publication scope change; review disclosure before adding private material.

## How we treat partial historical conversations

Early conversations are being reviewed as selected excerpts, **not complete transcripts**. An omitted response or unfinished pasted code block is not evidence that the actual application was broken or that a feature was never implemented. The log distinguishes what the discussion establishes, what the developer confirms, and what the private Git/code review verifies. Implementation dates are not inferred from an early proposal alone.

## How we evaluate future choices

For each new decision, record the problem, options, selected direction, reasons, evidence, tradeoffs, and conditions that would justify reconsideration. **Not choosing an option today does not mean ruling it out permanently.**

**Related:** [Engineering Achievements](ENGINEERING_ACHIEVEMENTS.md) · [Research](RESEARCH.md) · [Sprint 1 Retrospective](SPRINT_1_RETROSPECTIVE.md) · [Testing Evidence](TEST_RESULTS.md)

## Sprint 2 final offline verification — November 30, 2026

Keep startup checks separate from offline regressions. The initial gate passed seven scenarios, while a clean-worktree regression exposed and corrected hidden fixture dependencies. Do not initialize operational state merely to make a test pass. See [Test Results](TEST_RESULTS.md).
