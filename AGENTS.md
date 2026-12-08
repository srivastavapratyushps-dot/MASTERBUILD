# MASTERBUILD worker job sheet

Every human or AI worker starts a separate Markdown entry under `governance/work-log/` when beginning a session. Use date, worker name and a unique job identifier in the filename. Read the scope, function register and relevant previous handoff first. For work on a branch, record the branch and link the entry from the review request.

At sign-in record time with timezone, job ID, parent job if delegated, worker/tool, model identity as reported by the runtime, assignment and starting revision when available. Mark unavailable fields explicitly. At sign-out record time, work actually completed, files or commits, checks and evidence, decisions, open questions, status and next action. Distinguish worker completion from owner approval. Leave interrupted entries open for the next worker. Preserve prior workers' records. This repository is public; exclude private user data, credentials and confidential job details.

## Design order

Follow the [dynamic scenario methodology](docs/dynamic-scenario-methodology.md). Establish coverage and expected decisions across all six finance areas before selecting an implementation. Choose capabilities from the input, permitted evidence and validation needs. Use project examples to test the decision rules. Record unknown scenarios and unresolved decisions in the session handoff.
