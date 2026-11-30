# Sprint 2 â€” Market-Data Integrity, Indicator Parity and Quality Scoring

**Updated:** November 30, 2026  
**Project:** Trader Joe's Agent â€” KSU public engineering portfolio  
**Scope:** Public broker-independent analysis and tests; sanitized account of private integration.

## Objective and status

Make market-analysis inputs valid, explainable and testable **before** analysis or any trade decision. Preserve separate roles for raw-data integrity, quality diagnostics, candidate scoring, independent risk checks and operator-approved broker workflows.

**Implemented:** Public technical indicators, synthetic OHLCV validation and tests; private flat-RSI parity correction; private historical OHLCV validation before indicators in the scanner, trading workflow and position review; a private Balanced V1 quality **policy evaluator** with offline tests.

**Not yet implemented:** Calendar- and feed-aware quality measurements or application of numeric quality thresholds inside the private scanner. A passing quality evaluation is not execution authorization.

## Public implementation

The public `demo/` and `tests/` provide broker-independent coursework examples:

- Closing-price CSV import, date/value checks and summary reporting.
- SMA/EMA, Wilder RSI, MACD/histogram, Bollinger Bands, returns, volatility and rule-based trend classifications.
- `demo/market_data_validation.py` validates **every** supplied OHLCV bar for timezone-aware timestamps, duplicates, ordering, finite positive prices, consistent OHLC ranges, finite nonnegative volume and sufficient history.
- Optional gap and freshness checks require explicit inputs; exchange closures cannot be inferred from a simple minute-interval rule.
- `tools/compare_private_indicators.py` supports local synthetic parity checking without committing private code.

Run from the public repository root:

```powershell
python -m unittest discover -s tests -v
python -m demo.analyze_market demo/extended_sample_prices.csv --advanced
```

The developer subsequently recorded 42/42 public unit tests passing in 0.047 seconds at public revision `3261c94`.

## Private integration (sanitized summary)

The historical OHLCV gate was connected before indicator calculations in the private **trading workflow, scanner and existing-position review**. Malformed historical bars now trigger rejection before these paths calculate indicators. This supplements, rather than replaces, the independent market-session, latest-bar freshness, portfolio-risk and execution-permission checks.

The previously discovered flat-price RSI discrepancy was corrected privately so neutral flat series yield **RSI 50**, matching the public implementation. The developer separately reported **24/24 synthetic indicator parity comparisons** passing.

A private fail-closed startup integrity gate and caller-level order/position reconciliation contract tests were implemented and exercised. No runtime check automatically grants trading authority.

## Balanced V1 quality design

**Stage 1 â€” Integrity:** PASS/FAIL. Corrupt raw OHLCV cannot be redeemed by a numerical quality score.

**Stage 2 â€” Quality:** 0â€“100 diagnostic score from *measured* inputs. This is distinct from whether a stock is an attractive trading candidate.

| Quality measurement | Maximum points |
| --- | ---: |
| Historical coverage | 30 |
| Session/feed-aware freshness | 25 |
| Exchange-session completeness | 20 |
| Volume reliability | 15 |
| Feed/timeframe consistency | 10 |
| **Total** | **100** |

Score = sum of each measured 0â€“100 percentage Ã— its weight Ã· 100.

| Condition | Balanced V1 result | Candidate-scoring eligibility |
| --- | --- | --- |
| Raw OHLCV integrity fails | `INTEGRITY_FAILED` | Block |
| Required quality factor unavailable | `UNRATED` | Not eligible under proposed policy; do not fabricate a score |
| Complete score below 75 | `QUALITY_BLOCKED` | Block |
| 75 up to (but not including) 90 | `QUALITY_WARNING` | Eligible with warning |
| 90â€“100 | `QUALITY_GOOD` | Eligible |

**Current implementation boundary:** The Balanced V1 policy evaluator and unit tests are implemented **only privately**. The numeric quality policy is **not wired into scanner candidate filtering**. Exchange-calendar-aware session completeness, appropriate feed-delay handling and other factor measurements must be designed/tested first. These thresholds are experimental engineering defaults, not evidence of trading profitability.

## Test evidence â€” November 30, 2026

| Evidence | Observed result | Meaning |
| --- | --- | --- |
| Approved private offline regression | **25/25 scripts PASS, 0 FAIL** | Developer-provided complete terminal run after OHLCV integration; private revision `76efc25b7102fa4c2fdd3b6f91cb5e7df26e154f` |
| Private OHLCV validation unit tests | **15/15 PASS** (developer-reported) | Synthetic broker-free cases |
| Private Balanced V1 policy tests | **11/11 PASS** (developer-reported) | Boundary conditions, missing metrics, invalid inputs and hard integrity priority |
| Synthetic indicator parity | **24/24 PASS** (developer-reported) | Public/private calculation comparison |
| Public demo unit tests | **42/42 PASS** (0.047 seconds) | Educational public code, separate from private suites |

The 25 is a count of **scripts**, not unit-test methods, assertions or a coverage percentage. The runner stores dated reports and logs locally. Real Webull paper-order integration scripts are excluded; no broker-confirmed submission is established by these tests. See [TEST_RESULTS.md](TEST_RESULTS.md).

## Sprint 2 completion checklist

- [ ] **Documentation/evidence:** Reconcile public README, Sprint 2, architecture, test-results and roadmap; capture exact public test output and review published diffs.
- [x] **Integration-level failure injection (8/8 passed):** Prove corrupted bars never reach private indicator calculations, scanner candidate scoring or broker access in mocked tests.
- [x] **Private feature-branch review:** Inspect production changes and runtime-file protections; isolate legacy tests; reconcile branch and verify approved regression suite. Historical secret remediation and final release merge remain separate.
- [ ] **Coursework demo:** Show valid and invalid synthetic candles, quality-policy behavior and fail-closed boundaries without broker submission.

**Additional prerequisite for scanner enforcement:** Implement trustworthy, calendar-aware quality measurements and test them with realistic session/feed scenarios; do not pass invented percentages to the Balanced V1 policy.

## Boundaries

Neither a passing offline suite nor a quality score demonstrates real broker execution, profitability, comprehensive coverage or production readiness. Private credentials, account state, operational adapters and trade logs are not disclosed here.

Related: [Architecture](docs/ARCHITECTURE_OVERVIEW.md) Â· [Testing evidence](TEST_RESULTS.md) Â· [Roadmap](projectroadmap.md) Â· [Disclosure policy](DISCLOSURE_POLICY.md).

## Sprint 2 final offline verification — November 30, 2026

The developer completed a final isolated regression run on the reconciled private feature branch: **25/25 approved offline scripts passed, 0 failed**, at revision `bac9e700`. An initial isolated run passed 23/25; two legacy scripts depended on initialized order state. Temporary fixtures corrected those dependencies without weakening production fail-closed behavior. Both scripts passed the targeted rerun, and the full allowlist subsequently passed. A third legacy fill-handling test was also isolated and verified.

Separate developer-local verification on November 30 included 15/15 historical OHLCV unit tests, 11/11 Balanced V1 policy unit tests, 8/8 workflow failure-injection tests, seven startup scenarios, and 4/4 reconciliation contract tests. These are different kinds of evidence, recorded at their respective tested revisions. The public educational suite separately passed **42/42 unit tests in 0.047 seconds**, at public revision `3261c94`, using unittest discovery. This is developer-provided terminal evidence, not independent CI.

The reconciled private feature branch was published and was zero commits behind private main. The final release merge remains unconfirmed. Session/feed-aware quality measurements, numeric quality enforcement in the scanner, broader import-time client isolation, and the sanitized coursework demonstration remain open. Real paper-broker lifecycle verification is separate. No profitability, live-money readiness, independent CI certification or coverage percentage is claimed.

## End-of-day Sprint 2 closeout — November 30, 2026

The offline milestone is documented in [Sprint 2 closeout](SPRINT_2_CLOSEOUT.md). Experimental scanner policy wiring is committed separately, but tests and a production measurement provider remain outstanding. A read-only market discovery experiment and operational recovery review informed the [Sprint 3 plan](SPRINT_3.md) and [security engineering reflection](SECURITY_ENGINEERING_REFLECTION.md). The private release merge and operational readiness are not complete.
