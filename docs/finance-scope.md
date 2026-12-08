# Finance operations scope

Draft for owner review • 8 December 2026

Design order: agree on operations and boundaries → define scenarios and data requirements → approve acceptance tests → implement and validate functions.

| Proposed area | Work the toolkit would support | Boundary to settle before implementation |
|---|---|---|
| Financial records and assurance | Import, map and reconcile ledgers, statements and workbook formulas | Entity, period, currency, data rights and independent controls |
| Planning and management reporting | Compare budget with actuals, forecast cash and produce MIS reports | Actuals, forecasts and explanations must be distinguishable |
| Personal finance | Reconcile accounts, spending, holdings and net worth | Private records stay in the authorized environment; internal transfers require matching |
| Company research and valuation | Analyze statements, compare peers, model cash flows and document conclusions | Comparable periods, point-in-time evidence and explicit assumptions |
| Transactions, property and credit | Model deal financing, debt service, underwriting and downside cases | Distinguish reported deal terms from modeled scenarios |
| Portfolio and market research | Measure exposures, returns and risk; backtest or simulate strategies | Research and simulation only; define benchmarks, costs and data coverage |

Cross-cutting operations include permitted source acquisition, preservation of originals, normalization, independent numerical checks and delivery with reproduction instructions. Proposed scope excludes moving money, placing trades and issuing statutory audit opinions. No area in this draft establishes tested capability. Owner review should identify additions, exclusions and first-release priorities before scenario design.
