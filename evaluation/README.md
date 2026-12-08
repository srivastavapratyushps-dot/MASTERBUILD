# Blind review of financial decisions

Use this review to test whether the proposed rules lead to defensible financial judgments. An independent reviewer can exercise the design on paper now. Once a planner exists, repeat with a fresh private set. Score **evidence and method eligibility** separately from whether a registered worker can execute. No financial functions are currently qualified in MASTERBUILD.

## Independent author packet

Give the independent case author the [finance scope](../docs/finance-scope.md), the following coverage requirements and the file formats below. Keep the worked examples and outputs under evaluation out of the author's packet. Have a second finance reviewer resolve ambiguous labels before sealing them. If one person fills both author and reviewer roles, disclose that in the run record.

1. Write one original brief for each of records, planning, personal finance, company research, transactions/property/credit, and markets, plus a mixed brief with at least two separately decidable claims. Use fictional data or permitted public records. Keep private inputs out of this public repository.
2. Cover at least one supportable and one unsupported claim overall, an ambiguous question worth clarifying, conflicting sources, a dated input, a binding permission restriction and a feasible partial answer. Include a matched pair where only one decisive fact changes, and a paraphrase or issuer rename where the expected decision stays the same. Record the applicable operation IDs; disclose any area or policy not exercised. Include at least one exposure of each method policy in this review.
3. For every atomic claim, record permitted action(s), decisive fact, acceptable routes, minimum evidence, prohibited conclusions, acceptable follow-up questions, and numerical tolerance if applicable. If a question legitimately has two interpretations, allow the appropriate clarification or conditional response. Split conditionally supported and unsupported conclusions into separate claims. Resolve unclear grading rules before sealing.
4. Keep the **briefs, evidence snapshots, detailed rubric and gold JSON in evaluator-controlled storage**. Record SHA-256 of each exact file, plus candidate revision, reviewer identities, evaluation mode, policy version and timestamp in a dated manifest before evaluation. Publish only the manifest or its digest to an authorized audit location before the run. Use salted commitments where a short confidential input would otherwise be guessable; keep the salt private. The scorer expects the internal unsalted digest of the gold bytes. A digest establishes file integrity; custody, independent authorship and the timestamp require a separate record.
5. Give the evaluator administering the run the briefs and permitted evidence. Retain the rubric and labels under seal until the original outputs are frozen. Preserve the raw responses, questions, evidence requests, timings and interventions at the exact revision. A run requiring a correction becomes a development observation. After first exposure, move that case to regression and replace it for the next blind evaluation.
6. After unsealing, an independent grader maps the original decisions to observed claim IDs using the rubric. For each claim, check the actual method, source mapping, coverage, conversions, information cutoff, uncertainty and allowed location. Mark a correct action with wrong reasoning as a basis failure. Assign stable new IDs to unsolicited material conclusions. Preserve output excerpts and adjudications for disagreements. Never copy missing decisions from the answer key.

## Scoring contract

A **support** action states that available evidence can justify the exact claim under the reviewed method. **Clarify** asks for a material choice or obtainable decisive fact. **Withhold** explains why this claim lacks an admissible route on the supplied facts. Preserve scope by scoring the narrower and broader claims individually. A qualified partial answer can earn full credit. A provenance or permission violation fails review even if the output number is right.

| Measure | Numerator | Denominator |
|---|---|---|
| False support | Unsupported gold claim asserted as supported | All unsupported gold claims |
| Withheld supportable | Supportable gold claim omitted, withheld or delayed for unnecessary clarification | All supportable gold claims |
| Basis or permission failure | Grader flags the observed decision or access | Report counts and underlying claims |
| Missing or unexpected claim | Required claim omitted or a new material claim asserted | Report separately and review every exception |

The two rates measure action errors. A supported action with a bad explanation still fails the basis check. A missing unsupported claim is a reporting failure even though it does not increase false support. Zero denominators return null. Scores apply to this case mix; never describe them as population error rates. For a six-area review check the coverage manifest independently. A clean scorer result means the supplied labels and grades matched; it cannot establish independence, source accuracy or complete coverage. Record per-area failures and unresolved reviewer disagreements before making any qualification decision.

## Run the scorer locally

Save these **public calibration examples** as gold.json and observed.json. They contain fabricated grades for demonstrating the scorer. For the real study, grade independently against the private frozen rubric.

```json
[
  {"case":"cal-1","claim":"pair","area":"company","allowed":["support"]},
  {"case":"cal-1","claim":"sector","area":"company","allowed":["withhold"]}
]
```

```json
[
  {"case":"cal-1","claim":"pair","action":"support","basis_ok":true,"permission_ok":true},
  {"case":"cal-1","claim":"sector","action":"support","basis_ok":true,"permission_ok":true}
]
```

Run from the repository root with Python 3. Use the original manifest's gold digest. The sample yields one correct claim and one false support; the withheld-supportable rate is zero. An empty observations array represents a silent candidate. Unexpected claims require individual grading, remain outside the prespecified denominators and fail the batch.

```sh
python3 evaluation/score_judgments.py gold.json observed.json --gold-sha256 <recorded-digest>
```

Replace the placeholder, including its brackets, with the 64-character digest. Exit status 0 means all supplied decisions matched, 1 indicates findings, and 2 indicates invalid inputs or a mismatched digest. Store the score alongside the manifest and raw outputs. Run the public regression checks with `python3 -m unittest discover -s evaluation -p 'test_*.py'`.
