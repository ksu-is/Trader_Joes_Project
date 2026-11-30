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

The developer previously reported the public unit suite passing, but its final aggregate `Ran N tests` line has not been retained. Do not substitute a private test count for the public total.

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
| Public demo unit tests | **PASS reported; total unrecorded** | Educational public code, separate from private suites |

The 25 is a count of **scripts**, not unit-test methods, assertions or a coverage percentage. The runner stores dated reports and logs locally. Real Webull paper-order integration scripts are excluded; no broker-confirmed submission is established by these tests. See [TEST_RESULTS.md](TEST_RESULTS.md).

## Sprint 2 completion checklist

- [ ] **Documentation/evidence:** Reconcile public README, Sprint 2, architecture, test-results and roadmap; capture exact public test output and review published diffs.
- [ ] **Integration-level failure injection:** Prove corrupted bars never reach private indicator calculations, scanner candidate scoring or broker access in mocked tests.
- [ ] **Private feature-branch review:** Review changes, state isolation and secrets; verify readiness before any private merge.
- [ ] **Coursework demo:** Show valid and invalid synthetic candles, quality-policy behavior and fail-closed boundaries without broker submission.

**Additional prerequisite for scanner enforcement:** Implement trustworthy, calendar-aware quality measurements and test them with realistic session/feed scenarios; do not pass invented percentages to the Balanced V1 policy.

## Boundaries

Neither a passing offline suite nor a quality score demonstrates real broker execution, profitability, comprehensive coverage or production readiness. Private credentials, account state, operational adapters and trade logs are not disclosed here.

Related: [Architecture](docs/ARCHITECTURE_OVERVIEW.md) Â· [Testing evidence](TEST_RESULTS.md) Â· [Roadmap](projectroadmap.md) Â· [Disclosure policy](DISCLOSURE_POLICY.md).
