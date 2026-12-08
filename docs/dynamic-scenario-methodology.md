# How MASTERBUILD decides what work to do

Design baseline • all six finance areas • 8 December 2026

A user asks for an outcome. Identify each requested claim, the evidence that could establish it and the constraints on obtaining that evidence. Only then select capabilities and assign temporary workers. Project and company names are labels for reporting. They do not select workers. Use the [finance scope](finance-scope.md) to establish supported objectives and the [function register](function-register.md) to establish what can actually run.

## Describe the situation before choosing a route

Use these dimensions in combination for every area. Record unknowns explicitly. An unlisted combination can be classified by its properties; an unfamiliar objective goes to scope review.

| Dimension | Conditions that can change the decision |
|---|---|
| Requested result | Describe, reconcile, audit, compare, value, forecast, simulate or reproduce; single, mixed, ambiguous, unsupported |
| Subject and coverage | One or many accounts, entities, instruments, transactions or periods; complete roster, partial roster, unknown denominator |
| Permission and location | Private local-only, approved hosted, public with reuse restrictions, mixed public/private, expired or denied permission |
| Source and format | Owner records, primary filing, structured publication, permitted market data, manual assumption; structured, unfamiliar, unreadable or unavailable |
| Time and comparability | Current or historical as-of date, restatement, fiscal mismatch, stale quotation, incompatible unit, currency, accounting definition or settlement rule |
| Evidence and controls | Complete, missing, duplicate, conflicting, estimates, independent control, two copies with a shared origin, unverifiable |
| Feasibility | Reviewed capability available, composable, missing or incompatible; sufficient runtime, exhausted quota, interrupted job or changed inputs |
| Delivery | Whole result required, separable outputs, private artifact, publication rights, human review or unresolved decision |

## Decision sequence

1. Translate the brief into requested outputs, subjects, dates and material decisions. Ask one specific question when plausible interpretations change the result. Treat ambiguous input as unresolved.
2. For each output, determine minimum evidence, permitted location and independent checks. Inspect authorized source metadata before acquiring data. Split a mixed task into dependent and independent parts.
3. Construct candidate routes from approved capabilities with compatible inputs and outputs. Eliminate routes violating permission, time basis, accounting method, evidence floor or cost ceiling. Private input never moves as an automatic fallback.
4. Among eligible routes prefer full requested coverage, stronger traceability and independent checks, then lower resource usage. Break remaining ties by stable route identifier. Record rejected alternatives and decisive evidence. If independent outputs alone are feasible, offer a clearly scoped partial delivery; a material scope or methodology change needs user agreement.
5. Provision temporary workers only after route selection. An unavailable skill produces a development request. Newly discovered evidence triggers reassessment of affected outputs. Cap retries; preserve the last verified checkpoint and prevent duplicate acceptance.
6. Report an outcome per requested output: verified, partial with stated coverage, needs input or decision, paused for capacity, unsupported, or failed validation. Only verified outputs count toward full completion. Keep sources, checks, exceptions, decisions and reproduction instructions with the result.

## Scenario map across the six areas

Read each cell as an input condition followed by its expected decision. These cases describe how to decide even while the registry has zero verified functions.

| Area | Best case | Recoverable complication | Partial or clarification | Worst case |
|---|---|---|---|---|
| Records and assurance | Workbook, ledger and independent controls agree → verify rows, formulas and totals | Duplicate import → identify by source and stable row identity, retain legitimate identical transactions, rerun controls | Workbook without ledger → offer formula-consistency review; underlying balances remain unverified | Conflicting controls or corrupt source → quarantine affected inputs and withhold assurance |
| Planning and MIS | Approved budget, actuals and matching coverage → reconcile and rank variances | Fiscal periods or cost centers differ → apply an authorized mapping and test totals on both sides | Actuals only → request approved budget; descriptive spend can proceed separately | Offset errors hide missing rows, or competing budgets lack authority → block affected comparisons even if totals match |
| Personal finance | All authorized accounts and opening/closing balances → reconcile locally and match transfers | Overlapping statement exports → remove proven duplicates and preserve lineage | Missing account → show covered-account cash flow only; request holdings/liabilities before net worth | Local-only records plus hosted-only processing → pause; never transfer records to finish |
| Company research and valuation | Dated filings, prices and aligned peer definitions → build and verify comparison or valuation | Different fiscal years or share classes → harmonize using documented adjustments; retest eligibility | Missing forecasts or peers → offer supported historical comparisons and qualify peer coverage | As-of research has only later restatements, or denominator is economically unusable → withhold affected metrics or conclusion |
| Transactions, property and credit | Sourced consideration, financing, asset cash flows and timelines → select deal, property or credit calculations based on requested output | Amended terms → separate versions by effective date, rebalance financing and rerun dependent returns | Proposed synergy, occupancy or exit terms → model explicitly labeled scenarios; distinguish observed facts | Failed deal represented as completed, unbalanced funding or unresolved debt terms → block dependent valuation or returns |
| Portfolio and market research | Dated holdings/universe, prices, costs and benchmark or event rules/depth → choose exposure, backtest or paper-execution route | Corporate action, changing universe or stale snapshot → use permitted point-in-time correction and recheck | Missing depth or fees → theoretical price relation only; missing benchmark → restrict relative performance | Look-ahead data, incompatible settlements or request for a live order → reject the affected route |

## Interactions a single-area checklist misses

| Situation | Expected decision |
|---|---|
| Private holdings plus public-company research | Retrieve public facts using company identifiers only when permitted. Join with holdings locally. If even the identifiers are confidential, use an approved local snapshot or request permission. |
| Same thesis, different date | Today's filing may support current research. An as-of job requires a version available by the requested date. Block only the historical conclusion if the archive is missing. |
| Finished calculation, no permission to redistribute source | Keep restricted materials in the permitted location. Produce references or a permitted summary only if the license and requested output allow it. |
| Strong evidence, runner out of minutes | Pause at a verified checkpoint. Offer a permitted execution environment. Resume only after checking input hashes, version and completed outputs. |
| Mixed request with an unknown calculation | Separate supported outputs; describe the gap and dependency. Never invent a method or silently discard the requested output. |
| Original changes after validation | Invalidate dependent results, preserve the earlier record and revalidate against the newly authorized version. |

## Coverage gate before building

For each area, map **every in-scope operation** from the scope document to a request, required evidence, legal source routes, eligible capabilities, verification, expected output and stop condition. Cover best, degraded, ambiguous, conflicting, forbidden, interrupted and unknown cases wherever applicable. Mark genuinely inapplicable combinations with reasons.

Exercise each materially different routing decision and high-impact interactions across dimensions. Change one decisive fact and check that the route changes appropriately; change the company name alone and check that it does not. Use a held-out brief in each area and at least one mixed-area brief. Record expected decisions before evaluating a planner. Where two choices are defensible, record the owner decision needed. Track uncovered operations and unresolved choices explicitly. Unseen inputs must have a safe outcome even when no reviewed route exists.

Current status: first cross-area map and expected decisions documented. Operation-by-operation coverage, held-out exercises and owner review remain open. All areas go through this gate before selecting the first implementation or designing workers.
