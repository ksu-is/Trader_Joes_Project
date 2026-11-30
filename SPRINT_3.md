# Sprint 3 — Scalable Market Discovery and Infrastructure Security

**Planning date:** November 30, 2026 | **Status:** Proposed engineering plan; course dates unconfirmed.

## Objective

Build a measurable, scalable US equity discovery workflow with a preference for growth companies, without excluding otherwise eligible opportunities. Benchmark existing free market-data infrastructure before adding providers. Preserve the independent integrity, risk and authorization boundaries established in Sprint 2.

## Work packages and acceptance criteria

| Priority | Work package | Completion evidence |
| --- | --- | --- |
| P0 | Credential security and operational recovery | Confirm old credentials and tokens revoked; inspect account activity; preserve and validate operational records; document recovery; establish secret scanning and protected backups. |
| P0 | Sprint 2 release integration | Resolve pending private release review; verify exact release revision and rerun offline checks if code changes. |
| P1 | Scanner quality integration | Verify experimental integration tests; develop trustworthy session/feed-aware measurements for all required factors; missing measurements remain unrated; no execution authority. |
| P1 | Market-data capacity research | Create a read-only benchmark runner; record tested revision, sample size, request counts, elapsed time, errors, data completeness and resource use. |
| P2 | Dynamic equity universe | Discover listed common stocks; distinguish funds and unsupported instruments; report exclusions and actual data availability. |
| P2 | Incremental optimization | Compare sequential retrieval with batching, caching and incremental updates using equivalent workloads; add bounded concurrency only if evidence justifies it. |
| P3 | Growth preference | Explore fundamental data and a separately testable ranking preference; compare against technical-only baseline without hard-excluding non-growth stocks. |
| P3 | Additional providers | Evaluate only if measured capacity or coverage limitations persist after optimization. |

## Benchmark method

Use repeatable fixed samples, comparable session conditions, bounded request budgets and explicit stopping criteria. Distinguish logical fetch calls from HTTP requests and pagination. Record failures and missing symbols, not merely successful requests. No order execution or operational state writes. Start small, scale gradually, and stop on throttling, excessive latency, incomplete data or resource pressure. Do not publish private performance measurements without disclosure review.

## Definition of done

A reproducible benchmark establishes sustainable capacity for a defined workload; the discovery universe is classified and data availability measured; quality integration has verified inputs and offline tests; security and recovery prerequisites are documented. A new provider is a decision based on evidence, not a default deliverable. Real paper-broker validation remains a separate controlled milestone. No live trading readiness is claimed.

Related: [Sprint 2 closeout](SPRINT_2_CLOSEOUT.md) · [Retrospective](SPRINT_2_RETROSPECTIVE.md) · [Roadmap](projectroadmap.md).
