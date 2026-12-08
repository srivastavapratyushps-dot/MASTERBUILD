# Decision tree and sequencer

Proposed design, 8 December 2026. This operationalizes the [cross-area methodology](dynamic-scenario-methodology.md). The [function register](function-register.md) currently lists zero verified functions.

Use the [financial operation decision table](finance-operation-decisions.md) to identify evidence requirements, material questions and stopping points for each requested result.

## One entry point, two decisions

Identification returns a decision for each requested output, the facts that determined it and the unresolved conditions. Sequencing accepts an eligible route and returns an ordered dependency graph. A route can be known while evidence is missing. Keep that state so supplying a missing file resumes the same job.

```mermaid
flowchart TD
 A[Brief, desired outputs, authorized file metadata] --> B[Split into claims and record known facts once]
 B --> C{Is the result clear enough to shortlist?}
 C -->|No| Q[Ask the smallest question that changes the decision]
 Q -->|New fact| B
 C -->|Yes| D[Look up routes by output and subject]
 D --> E{Any permitted route within scope?}
 E -->|None| X[Record scope, permission or capability gap]
 E -->|Unknown permission| Q
 E -->|Yes| F{Evidence available or obtainable?}
 F -->|Missing| M[Name missing evidence and preserve unaffected work]
 F -->|Yes| G{Reviewed skills and independent checks available?}
 G -->|No| X
 G -->|Yes| H[Select eligible route and resolve prerequisites backwards]
 H --> I[Sequence shared inputs, calculations and independent checks]
 I --> J{Checks pass for this output?}
 J -->|Yes| K[Package output, evidence and opening instructions]
 J -->|No| L[Record exception and invalidate dependent outputs]
```

## Fast identification

1. Read explicit deliverables, subject, date, permissions and approved file metadata once. A keyword can suggest several objectives. Preserve plausible interpretations when they lead to materially different outputs.
2. Index operation records by the output they can produce and the subject they support. Retrieve **all** matching candidates across areas. Use a complete catalogue lookup on an index miss or unrecognized expression before declaring an unknown goal. Catalogue revisions invalidate the index.
3. Apply cheap decisive constraints first: prohibited action, private-data location, requested period and permitted source. Keep unknowns distinct from failed checks. Defer expensive downloads, full workbook parsing and worker provisioning until a route requires them.
4. For remaining ambiguity, use facts already supplied. Among similarly inexpensive clarification questions choose the one that leaves the smallest **largest remaining candidate group** across its possible answers. This minimizes worst-case ambiguity without assuming historical probabilities. If every surviving route yields the same result under the same permissions and evidence requirements, use the documented ranking; the user need not choose an internal method.
5. Stop searching when all requested outputs have an eligible route or a specific unresolved decision. Bound candidate expansion, retries and clarification attempts. If the exploration budget expires, report an incomplete search and retain candidates. An incomplete search cannot establish that a task is unsupported.

## Sequencing rule

A capability declares its typed inputs, outputs, required permissions, approved method version, independent validation and resource bounds. Starting at a requested output, find eligible producers, then resolve each missing prerequisite recursively. Reject circular dependencies. Rank feasible routes by requested coverage, evidence strength, then resource cost and stable identifier. Never trade a mandatory control for speed.

Execute in forward dependency order. Share a prerequisite only when source version, date, units, authorization and execution location agree. Run independent steps concurrently within the resource allowance. A changed input invalidates only its descendants. Pause on exhaustion and resume from validated checkpoints. A failed check blocks its dependent claim; a material change in deliverable goes back to the user. Keep the plan and the evidence of actual execution separately inspectable.

## Cross-area decision examples

| Requested result | Decisive fact | Change in route |
|---|---|---|
| Verify a workbook balance | Independent ledger available? | Reconcile to the ledger or offer a formula-only inspection |
| Explain an expense overrun | Contemporaneous evidence of cause available? | Calculate the movement in both cases; attribute a cause only with supporting evidence |
| Compare personal holdings to a benchmark | Exposure today or performance over time? | Current positions and benchmark weights can support exposure; performance requires dated values, flows and benchmark history consistent with the return method |
| Value a company historically | Which filing was available on the valuation date? | Use a point-in-time source or pause the affected conclusion |
| Assess a property acquisition | Lender coverage or sponsor return? | Share property cash flows; branch into debt-service coverage, equity cash flows, or both |
| Assess apparent event-market arbitrage | Are settlement rules, simultaneous depth and costs established? | Distinguish a theoretical relationship from a paper execution supported by evidence |

For a mixed private-holdings and public-research job, compute the public and private prerequisites separately when permission permits. Join locally. If the owner asks for exposure and performance but provides only today's holdings, preserve the exposure path and explain the missing return history.

## How to prove the speedup

Before implementation, label expected decisions for ordinary, ambiguous, mixed, blocked and unfamiliar briefs in every finance area. Include identical wording with a single decisive fact changed, paraphrases and unseen combinations. Keep evaluation cases separate from design examples.

Compare the indexed and exhaustive routes on the same catalogue, hardware, permissions and briefs. Record cold and warm median and 95th-percentile identification time, candidates examined, user questions, evidence reads, and wrong or premature decisions. Measure time waiting for a human separately. Correctness requires the expected eligible routes, blockers and clarification decisions, including zero permission violations and zero false verified outputs. Compare each approach against expected decisions as well as each other. Only retain an optimization if correctness holds and measured time or user effort improves. No latency or accuracy result has been measured yet.
