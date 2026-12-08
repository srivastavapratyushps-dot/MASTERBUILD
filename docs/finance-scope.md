# Finance operations scope

Development scope v1 • 8 December 2026

Design order: agree on operations and boundaries → define scenarios and data requirements → approve acceptance tests → implement and validate functions.

| Finance area | Work the toolkit would support | Design boundary |
|---|---|---|
| Financial records and assurance | Import, map and reconcile ledgers, statements and workbook formulas | Entity, period, currency, data rights and independent controls |
| Planning and management reporting | Compare budget with actuals, forecast cash and produce MIS reports | Actuals, forecasts and explanations must be distinguishable |
| Personal finance | Reconcile accounts, spending, holdings and net worth | Private records stay in the authorized environment; internal transfers require matching |
| Company research and valuation | Analyze statements, compare peers, model cash flows and document conclusions | Comparable periods, point-in-time evidence and explicit assumptions |
| Transactions, property and credit | Model deal financing, debt service, underwriting and downside cases | Distinguish reported deal terms from modeled scenarios |
| Portfolio and market research | Measure exposures, returns and risk; backtest or simulate strategies | Research and simulation only; define benchmarks, costs and data coverage |

Cross-cutting operations include permitted source acquisition, preservation of originals, normalization, independent numerical checks and delivery with reproduction instructions. Scope excludes moving money, placing trades and issuing statutory audit opinions. The six areas define permissible work. The eight flagships below are the planned projects in their original build order. Private personal finance and standalone workbook inspection remain in scope even when a job belongs to no flagship.

## Original flagship coverage

Source of scope: owner-supplied MASTERBUILD V1.3 §§1 and 9. The following capabilities and acceptance anchors guide scenario design. Implementation and independent qualification are recorded separately in the [function register](function-register.md).

| Order | Project and primary area | Planned operations and deliverables | Evidence required for acceptance |
|---|---|---|---|
| 1 | P06 CFO / FP&A Operating Model & MIS Suite · Planning | Budget vs actual, rolling forecasts, revenue and operating expenses, working capital, receivables aging, cash flow, profitability, scenarios, Excel dashboards and management packs | Reconciled statements, complete period coverage, independently checked variances and working exports |
| 2 | P07 Institutional Comparable Company Analysis & Valuation Engine · Company research | Normalize peer financials, screen peers, bridge equity to enterprise value, compute EV/revenue, EV/EBITDA and P/E, historical and supported forward multiples, quartiles, medians, implied ranges and sensitivities; workbook and valuation presentation | Reproducible peer selection, aligned periods and units, documented bridge adjustments and explicit missing values |
| 3 | P01 Institutional Equity Research Terminal · Company research | Historical statements, integrated forecasts, DCF, comparable valuation, thesis, earnings analysis, sensitivities, dashboard, initiation report and paper portfolio tracking | Sourced history, justified assumptions, reconciled forecasts and reproducible valuations |
| 4 | P03 Private Equity LBO & Investment Committee Lab · Transactions | Purchase price, sources and uses, debt tranches, amortization, interest, cash sweeps, sponsor equity, operating and exit scenarios, MOIC, IRR, sensitivities and investment committee memo | Balanced funding, consistent financing flows and independently recomputed sponsor returns |
| 5 | P05 Real Estate Investment & Credit Underwriting Studio · Property and credit | Property underwriting, development cash flow, construction and financing, debt-service coverage, loan-to-value, project and equity IRR, breakeven occupancy or sales, downside cases, credit memo and feasibility dashboard | Evidenced or labeled hypothetical assumptions, checked loan schedules and reproducible returns |
| 6 | P02 Standalone M&A Transaction Intelligence & Deal Forensics · Transactions | Sourced historical deal registry, normalized values, deal structures, precedent valuation, pro forma impacts, synergy scenarios, regulatory/execution risk, failed deals and transaction memos | Event and source lineage, numerical reconciliation and separate reported outcomes and scenarios. Independent project with no access to the separate portal |
| 7 | P13 Kalshi Mispricing & Arbitrage Research Engine · Market research | Permitted event-contract data, outcome definitions, implied probabilities, mutually exclusive and related contracts, spreads, depth, fees, latency, slippage, paper execution, dashboard and historical evaluation where supported | Check settlement rules and executability after costs and available depth. Research and simulation only |
| 8 | P04 Quantitative Portfolio Research & Backtesting Lab · Portfolio research | Factors, signals, portfolio construction, benchmarks, historical and walk-forward tests, attribution, costs, drawdown, performance, notebooks and dashboard | Point-in-time inputs, checks for look-ahead and survivorship bias, separate training/evaluation windows and reproducible net returns |

The original specialist modules extend these projects through shared functions: P08 earnings events and forecast accuracy (P01/P04), P09 failed-deal forensics (P02), P10 startup valuation and venture diligence (P07/P03), P11 sector research and publication (P01/P07), P12 acquisition and search-fund simulation (P03/P02), and P14 trading comps versus precedent transactions (P07/P02). They introduce no additional flagship priority.

New financial standards, practices or requests enter through the function register. Record applicability, effective date, affected functions and review evidence before adopting a change. Scope membership alone confers no execution capability.
