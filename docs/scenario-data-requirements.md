# Scenario and data requirements • first pass

These are design cases. Start with the requested decision and deliverable, then determine what evidence, permissions and capabilities are sufficient. A job may span several areas. Each row gives a starting route and a condition that changes the outcome.

| User request | Minimum evidence and route | Acceptance or exception | User receives |
|---|---|---|---|
| P06: Explain this month's expense overruns | In the approved private environment, import the approved monthly budget, actual ledger, expected account roster, independently produced controls and source-row mapping for the same entity, currency and period | Reconcile coverage and totals, independently recompute signed variances; label missing business explanations as open questions | MIS pack, ranked variances and evidence index |
| P07: Compare my company with its peers as of a date | Obtain permitted dated filings, price/share-count evidence, debt/cash adjustments and peer criteria; use authorized exports if needed | Verify periods, units, share classes and bridge; flag unusable multiples and show effects of exclusions | Comps workbook, valuation range and peer-selection record |
| P01: Value a company from public filings | Collect historical statements, dated market inputs and explicit forecast assumptions | Tie history to filings and independently recompute valuation sensitivities; disclose missing inputs | Initiation report and inspectable model |
| P03: Evaluate a leveraged acquisition | Obtain a term sheet or labeled scenario terms, price, operations, debt schedule and exit assumptions | Balance sources and uses; recompute sponsor cash flows and returns; request missing financing terms | LBO model and committee memo |
| P05: Underwrite a property downside case | Obtain rent roll or sales assumptions, development costs, debt terms and timing | Reconcile cash flow and debt service; separate sourced terms and hypothetical assumptions | Underwriting workbook and credit memo |
| P02: Compare a proposed acquisition with completed deals | Obtain dated permitted deal announcements, consideration terms, status and financials independently of the separate portal | Verify status and price basis; keep proposed synergies separate from realized outcomes | Precedent table and forensic memo |
| P13: Could two event contracts have been arbitraged? | Obtain settlement rules and permitted timestamped quotes, depth and fee schedules | Check payoff compatibility, simultaneous executable depth and costs; missing depth limits output to theoretical pricing | Paper-execution analysis with coverage limits |
| P04: Backtest a factor after costs | Obtain point-in-time universe, dated factor inputs, prices, corporate actions and benchmark | Verify information availability at each rebalance and out-of-sample results; disclose missing delistings and restrict claims | Reproduction package and net performance report |
| Personal finance: Where did my money go? | Import only authorized statements locally, account roster, date coverage and opening/closing balances | Match internal transfers and reconcile balances; identify omitted accounts before reporting household totals | Private spending summary and exceptions |
| Workbook assurance: Is this existing model reliable? | Inspect an authorized workbook, its assumptions and independently sourced controls | Trace formulas and recompute material outputs; distinguish arithmetic consistency from verification of underlying figures | Findings by cell, severity, evidence and unresolved checks |

## First scenario to detail: P06 monthly management reporting

1. Confirm the question, reporting month, currency, entity, budget version and whether the user wants a full pack or a subset.
2. When both exports, roster and independent controls are available, preserve the originals, map exact rows and verify every required account and total before calculating results.
3. When only actuals are available, request the approved budget for that period. A forecast or last year's actuals cannot stand in for it.
4. When totals tie but an account is missing or duplicated, return the affected rows for correction. A net-zero difference can hide two offsetting errors.
5. When values reconcile but a cause lacks evidence, publish the supported movement with an open management question. A zero budget produces an absolute variance and an undefined percentage.
6. Completion requires the workbook and management report to agree with the independently checked table. Deliver opening instructions, source references and reproduction steps in the permitted environment.

Next design step: specify P06 input fields, sign conventions, control provenance and expected results for ordinary, zero-budget, credit, missing-account and duplicate-row cases. Review those acceptance examples before implementation.
