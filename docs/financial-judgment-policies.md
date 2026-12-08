# Financial judgment policies for design review

Draft v0.1 · 9 December 2026 · applies to the [operation decision table](finance-operation-decisions.md). Effective for production only after independent review and registration of the exact method version. These are proposed toolkit policies. Numerical examples below use fictional inputs.

## Rules shared by all claims

A decision names the exact claim, unit of analysis, as-of time, evidence IDs, applicable policy version, binding condition, and the narrower output that survives. A missing permission stops the affected access first. Then establish evidence and method eligibility. Apply analytical thresholds only inside an eligible method. A calculation that passes a numerical tolerance cannot cure a missing source, wrong share class or unauthorized disclosure. A scenario can assume a value when the brief permits it. Keep that assumption visible through every downstream output.

Record facts with two clocks: when they describe the world and when they became observable. A later retrieval can establish an earlier public value if the archived vintage and its original publication time are supported. A newly restated value does not acquire the earlier publication time of the original release. When evidence changes, revisit each dependent claim and record the earlier decision.

## Peer sufficiency · C02–C05, C08, T07

Set the population and comparison objective before observing multiples. Record each candidate's issuer identity, economic activity, geography where material, accounting and earnings basis, capital structure where relevant, price date, and rationale. Two share classes of one issuer count as one economic peer for an issuer-level claim. Preserve excluded candidates and their reasons. A deal precedent needs its own transaction status, consideration basis, date and control characteristics.

| Requested conclusion | Decision rule | Defensible output when the rule fails |
|---|---|---|
| Named pair | One additional distinct eligible issuer is sufficient for that pair. Admit each multiple separately. Show both values, date and material comparability limitations. | Present the supported issuer's standalone metric and identify the missing or incompatible comparator. |
| Description of a selected group | Identify every included issuer. Report the observed values and exact eligible count. With at least two values a sample median is defined for this policy. Label the selected group, weighting and quartile convention if used. A small group is best shown in full. | Retain individual comparisons. Missing or economically unusable denominators are explicit exclusions. |
| Direction or range for a reference population | Predeclare the population, coverage measure and weighting that match the question. Document representation of material business segments and effects of missing issuers. Compare the target with the base group, plausible inclusions/exclusions and, where meaningful, leave-one-issuer-out results. | If the premium changes sign or an unrepresented segment could reverse it, show the sample and sensitivity. Withhold a stable population-wide direction. |
| Fair-value inference | In addition to peer coverage, establish why differences in growth, profitability, risk and financing permit applying the multiple to this target. Reconcile the target denominator and equity/enterprise bridge. | A reliable premium/discount to a named group can still be reported. A premium by itself leaves fair value unresolved. |

No universal issuer count establishes representativeness. If the method depends on a count, coverage threshold or stability margin, freeze its value, rationale and approving reviewer before selection. A complete two-issuer universe can establish its observed distribution even though it provides weak evidence for a broader inference. Report actual membership and uncertainty.

## Price age and observability · C03–C05, H03, M01–M04, M06–M07

Record instrument and share class, venue, currency, time zone, market calendar, quote type, observation time, first-available time, source vintage and adjustment basis. Store elapsed clock time and missed eligible trading sessions separately. Confirm that currency, units and corporate-action treatment align with the denominator or positions.

| Requested basis | Eligible price | Boundary or fallback |
|---|---|---|
| Exact official close on a named session | Verified official close for that instrument and session, observable by the decision cutoff. | Holiday, halt without an eligible close, missing record or cutoff before publication leaves this exact claim unresolved. Report the last observed close separately when useful. |
| Latest available completed close as of a time | Most recent scheduled eligible session completed by cutoff, with an observable price. Apply the declared calendar and disclose the actual timestamp. | A weekend may involve zero missed sessions. A suspension, missing scheduled observation or intervening material news changes the interpretation. A verified historical close stays reportable. A current mark needs its own reviewed exception or alternative method. |
| Historical valuation across venues | Align all legs to the declared information cutoff. Local closing timestamps may differ. Apply the same documented alignment convention and check events between closes. | Withhold claims of simultaneous pricing when the observations are asynchronous. A dated comparison can still proceed on a disclosed basis if appropriate. |
| Hypothetical execution | Require the correct side, size, timestamps, source granularity, depth, fees and a predeclared latency/validity model. Require joint fill feasibility for multi-leg claims. | Last trades and end-of-day closes alone support a price observation. Even quotes sharing a timestamp can be snapshots too coarse to support a common executable size. |
| Illiquid assets, appraisals and private holdings | Use a dated, reviewed valuation method suited to the instrument. Show observation age and material changes through cutoff. | Report a historical appraisal or explicitly assumed scenario with its date. Withhold claims of an observable current market price. |

For an exact-session rule, allowable missed sessions are zero. For other stale-mark exceptions or latency assumptions, require an instrument- and purpose-specific limit with units, trading calendar, rationale and reviewer. If absent, report the observed datum and request the missing convention only when it affects the deliverable. IFRS 13 supplies measurement-date context for applicable financial reporting. These quote-admission rules are toolkit design choices.

## Materiality and decision boundaries · R02–R04, B01–B06, H01–H03, C08, T03–T06, M02/M05

Keep three decisions separate in the record: arithmetic precision, prioritization for the reader, and whether the evidence supports the claim. Preserve the full exception ledger at original precision.

| Purpose | Rule | Boundary or fallback |
|---|---|---|
| Reconciliation | Compare unrounded values on matching bases. For rounded publications derive a possible interval from each source's precision and rounding convention. Separately check population, signs, duplicates and line-level differences. | If residuals fall within the possible rounding bound, label them consistent with rounding. Establishing their actual cause requires additional evidence. Offsetting errors still require investigation. |
| Management reporting | Freeze the approved absolute and/or relative threshold, reference amount, comparison operator, unit, aggregation level and qualitative overrides. Specify whether criteria combine with AND or OR. | With no approved threshold provide a ranked exception list and measured amounts. A zero denominator permits absolute variance and leaves the percentage undefined. |
| Decision impact | Bound uncertainty on the decision variable and evaluate the specified predicate on the entire interval. Test aggregates and offsetting amounts separately. | If both outcomes are possible, disclose the interval and withhold the direction or compliance conclusion. If every admissible value gives the same answer, state it with its scope and uncertainty. |
| Qualitative matters | Review changes to sign, loss/profit, contractual compliance, source permissions, fraud indicators, classification and omitted entities independently of magnitude, as applicable. | A threshold cannot waive a hard control. An unexplained amount can remain open even when it does not change the decision under review. |

For a contractual minimum of 1.25× inclusive, an evidenced DSCR range of [1.25, 1.27] satisfies the numerical test. A range of [1.24, 1.27] crosses it. Use the contract's actual numerator, denominator, test date, precision and operator. If the contract is missing, report analytical coverage and withhold contractual compliance. This does not determine compliance with other covenants. Financial-reporting materiality is scoped to its governing framework and intended users. A management alert threshold conveys no audit assurance.

## Risk estimation windows · M03–M05

Freeze the estimand, frequency, lookback, minimum usable observations, handling of missing values, rebalance cutoff and development/evaluation boundary before looking at results. Require matching asset and benchmark return intervals for relative risk. Count actual usable observations after alignment. Carry missing returns explicitly. A window with the requested calendar span can still be deficient. Report shorter-window realized statistics only under their own labels. Reusing an evaluation period for tuning converts it to development evidence. Risk estimates and parameter choices require review for the instrument, horizon and decision.

## Worked decision checks

These open examples exercise the policy on paper. All other evidence and permissions are held constant in each change. The numerical comparisons can be reproduced directly.

| Input or one-fact change | Expected judgment |
|---|---|
| Target P/E 15×. The three eligible peers trade at 10×, 12×, 20×. | Median 12× and observed premium 25%. Excluding the 10× issuer gives median 16× and discount 6.25%. If exclusion is plausible, report both results and withhold a stable premium claim. |
| A second listing of the 20× issuer enters the data feed. | Unique peer count remains three. Repeating the listing would move the median to 16× and reverse the headline without a single new economic peer. |
| Friday's official close exists. Sunday is a non-session. The request says “latest completed close,” then changes to “official Sunday close.” | Friday qualifies for the first claim under the stated calendar. No Sunday session exists for the second. Show Friday's date. |
| Tuesday's close is observable at 16:05. The research cutoff changes from 16:06 to 16:04, same venue and time zone. | Tuesday's price is admissible for the first cutoff only. Retain it for later analysis and use only earlier observable inputs for the second. |
| Two ledger errors of +40 and −40 occur in different accounts. | Net discrepancy is zero, gross discrepancy is 80. Preserve both exceptions. An aggregate tie cannot support a reconciled-account claim. |
| A decision uses a strict threshold above 100. An evidence-supported range changes from [101, 104] to [100, 104]. | The first interval supports “above 100.” The second permits equality and leaves that claim unresolved. |
| A predeclared risk method needs 60 paired weekly returns. One apparent pair comes from disjoint weeks. | The usable count falls from 60 to 59. Withhold the specified estimate and show data coverage. |
 
## Sources and scope

- [CFA Institute, Market-Based Valuation](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/market-based-valuation-price-enterprise-value-multiples) informs the use of fundamentals, comparable definitions and group statistics. The coverage and sensitivity tests above are proposed local rules.
- [IFRS Foundation, IFRS 13](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-13-fair-value-measurement/) gives the measurement-date basis where the standard applies.
- [IASB, definition of material](https://www.ifrs.org/news-and-events/news/2018/10/iasb-clarifies-its-definition-of-material/) informs the financial-reporting discussion. Covenant and internal management decisions use their own governing terms.

For independent evaluation, use the [blind review procedure](../evaluation/README.md). Approval date, reviewer and production function versions remain open.
