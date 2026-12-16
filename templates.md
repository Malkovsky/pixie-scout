# Linear and GitHub templates for pixie-succinct

Projects, issues and comments in the public `pixie-succinct` team are workspace-visible. Share results and discussion there. Use IDs or access-controlled references for restricted artifacts. Keep blind review packets, private messages and credentials off the board. For a rehearsal, fill in templates locally. Replace angle brackets and use `unknown` where evidence is missing. [Workflow](workflow.md) defines transitions, [fitness](fitness.md) defines points, and [publishing](publishing.md) defines permissions. A completed form grants none.

## AI signature

Start every AI-authored Linear comment and reply with this header, including claims, handoffs and short acknowledgments. Use it for AI-created issue and project descriptions, documents and updates too. When editing human text, sign only the AI contribution.

```text
[AI | <role> | <runner ID>]
Model: <model ID or unknown> | Assignment: <assignment ID>
```

Both fields are mandatory. Use `Model: unknown` only when the runner cannot identify the authoring model. Never guess from the approved pool. Use the same assignment ID from claim through handoff. For coordination outside a claim, use a unique run-scoped ID such as `run-123/coordination`. Human comments need no signature.

## Project: bounded search direction

```text
Title: Search <repository set or ecosystem> for <workload/problem>
Proposed by: <human/AI, name> | Owner: <owner> | Team: pixie-succinct
Question: <what would count as a concrete application?>
Search brief: <sources/repos, queries, inclusions, exclusions>
Stop after: <coverage or time boundary>; deliver <issue links or empty report>
```

Keep the project description unchanged during discovery. Use a signed project comment for the claim and this signed handoff for results:

```text
[AI | Scout | <runner ID>]
Model: <model ID or unknown> | Assignment: <assignment ID>

Discovery: <completed or interrupted> | Coverage: <what was searched and limits>
Findings: <evidence, linked leads or none> | Next: <owner and action>
Active: <this assignment> | Charge: project | Claim released: <UTC timestamp>
Allocated: <amount or run-funded> | Spent: <cumulative discovery time> | Remaining: <time or unset>
```

## Issue: one application

```text
Title: <target repo>: <workload> hits <concrete problem>
Target/base revision: <repo@sha> | Optional project: <link/none>
Source: <original report/permalink>; independent corroboration: <links/none>
Repeated citations of the same source: <links/none>
Affected users/workload: <who, input, observed symptom and evidence>
Code/evidence permalinks: <revision + lines, benchmark, maintainer signal>
Plausible Pixie application: <why it might address the symptom>
Simpler alternative to compare: <non-Pixie fix/status quo>
Duplicate check: <active AND closed queries by repo, workload and problem; hits>
Existing match: <append evidence there instead of filing; keep its state>
Related applications in other repos: <links and relationship>
Contribution/AI policy: <links, constraints, prior-contact requirement>
State / disposition / reason: <Backlog / pending / ...> | Owner: <name>
Repository snapshot: <UTC check time, stars, default branch, latest commit link and date>
Expected fitness: <benchmark + impact + ease + maintenance + stars + activity = n/85; assumptions>
Verified fitness: <same breakdown; evidence or unknowns>; regressions: <details>
Before Integration: <allocated / run-funded> | Spent: <time> | Remaining: <time or unset>
Since first Integration entry (exempt): <cumulative time including rework>
Next action: <actor, bounded action, stop condition>; notify via <route/none>
```

## Temporary Linear claim and handback

Follow [operations.md](operations.md) for Coordinator and enrollment rules. Keep one active owner per issue. Check for an existing claim or human takeover before starting. Delegates do not claim separately. Update last progress during work and release the claim at handback before ownership changes. Never automatically pick up Human research review or Human PR review.

```text
Issue/project: <ref> | Active owner: <one owner> | Claim: <active / released>
Assignment allowance: <time or scope boundary>
Scout revision: <commit, local edits if any> | Authority: <manual request / weekly budget / staging event / approved package / maintainer request>
Runner: <id> | Session: <id> | Role: <role>
Provider: <id or unknown> | Variant: <reasoning variant or unknown>
Start: <timestamp> | Last progress: <timestamp and concrete result>
Handback: <pending or time, outcome, remaining work, next owner/action>
```

Use the [accounting rules](workflow.md#linear-time-accounting). Include time in the usual results comment, never in an extra time-only comment. For issues, also update cumulative totals in the issue description.

```text
[AI | Investigator | desktop]
Model: unknown | Assignment: run-123/task-2

Research completed
Prototype passes the baseline tests. Next: independent review.
Active: 32m | Charge: issue | Claim released: 14:32 UTC
Allocated: 2h | Spent: 32m | Remaining: 1h 28m
```

For interruptions, replace `completed` with `interrupted` and note where to resume. Use `Charge: project` for discovery. From first entry into Integration, record **all** work as `Charge: exempt`, including staging, reviews, publication, maintainer feedback and rework even if the state moves back. Track active and cumulative exempt time without reducing the remaining budget.

## Assignment brief and handback

```text
Issue/project: <ref> | Mode: <offline rehearsal / explicitly enrolled live work>
Scout instructions: <commit and relevant local edits from coordinator>
Owner: <name> | Runner, run ID and role: <ids> | Enrollment/scope ref: <ref/none>
Claim check: <current owner, competing claim or human takeover?>
Input: <pinned artifacts>; deliver: <specific output>; out of scope: <limits>
Entry: <prior state and transition ref> | Follow-up: <request link, question, previous review and reusable evidence if applicable>
Allowed reads/writes/execution: <scope>; boundary: <verified mode, operator attestation or static-only>
Stop: <budget/time, question answered, takeover or blocker>
Handback: <spent, private output refs, what remains, next owner/action>
Extension if needed: <unanswered question, extra cost, decision enabled>; wait for human.
```

## Experiment record and blind packet

At `Research -> AI research review`, queue the packet and close the worker's claim. Review is a separate assignment. At pickup, give a fresh independent reviewer only this block, its evidence, the rubric and the assignment constraints. Do not send the scored issue, author discussion, or links that reveal estimates. Preserve adverse results.

```text
Target/problem and source permalinks: <links and concrete claim to test>
Follow-up, if applicable: <neutral test question only; withhold scored discussion and feedback links until reveal>
Repository snapshot: <UTC check time, stars, default branch, latest commit link and date>
Baseline: <base SHA>; candidate: <exact private patch ID/digest or no patch>
Before and after: <call sites, types, representation, construction, operations and storage costs>
Pixie implementation facts: <revision, header, symbol, configuration, operations or none; list variants actually measured>
If no benchmark: <pinned mandatory behavior and evidence ruling out viable alternatives>
Alternatives: <what changed in each, including simpler non-Pixie option>
Workload: <fixture/version, size/distribution, why representative>
Environment: <hardware, OS, toolchain/deps, build flags>
C++ method: <ai_for_cpp commit and skills used, or native method; adaptations and limits>
Reproduce: <setup, build, correctness check, benchmark commands, expected outputs>
Timed boundary: <start/end, included/excluded work>; metric/unit/direction: <...>
Sampling: <warm-up, repetitions, ordering, variation>; raw outputs: <immutable refs>
Baseline / candidate / alternative: <values in same units, spread and delta>
Correctness, regressions and limitations: <checks/results, costs, unknowns>
Adoption: <production diff count/convention, excluded tests/benchmarks, upkeep>
Maintainer/workload evidence: <original benchmark, user reports, limits or unknown>
```

## Scorecards and discussion

Use the first block twice. The worker keeps theirs outside the blind packet. The reviewer returns a dated independent copy before receiving the worker's. Preserve both originals.

```text
Role/run/date/patch: <worker or independent reviewer, id, timestamp, digest>
Benchmark (25), impact (20), ease (10), maintenance (10), stars (10), activity (10):
  Expected: <six values, total /85, rationale for each>
  Verified: <six values, total /85, evidence for each; mark unknowns separately>
Strongest objection: <how the apparent benefit could disappear>
Test and result: <evidence/ref or missing test>; material regressions: <...>
Recommendation: <next action and why>
```

```text
Blind scorecard ref/time: <...>; worker scorecard disclosed at: <later time/ref>
Reviewer objection and test: <what happened>; worker response: <evidence or concession>
Final reviewer breakdown /85: <changes from blind estimate, why>
Unresolved disagreement: <state both positions or none>
Required test missing? <yes: return to Research with named test and owner / no>
After reveal, human request addressed? <request ref, evidence for each requested comparison, remaining gaps or not applicable>
Reviewer verdict after complete discussion: <Approve / Consider / Reject> | Why: <...>
If rejection proposed: <strongest case for continuing, alternatives tested, response, independent confirmation or disagreement>
Next: <Research for missing evidence / Dropped only under technical rejection rule / Human research review for decision>
Handback: <owner, evidence ref, revisit condition or next test, time>
```

<a id="human-review-summary"></a>

## Human research review summary

The Coordinator posts one signed Linear handoff after discussion. Use the investigator's implementation facts and measurements and the reviewer's final assessment. Keep the technical section even for negative results. If a reviewed rejection closes the issue, use the same structure with disposition and revisit conditions instead of a human decision. This comment doubles as the assignment's accounting entry.

Choose the Pixie classification that describes the candidate. **Direct integration** calls the library. **Adapted algorithm** reimplements a named Pixie algorithm. **Alternative solution** addresses the same problem independently. **Not applicable** requires evidence ruling out the Pixie approach. **Unexplored** means there is only an untested hypothesis. When a non-Pixie candidate was measured, also say whether the Pixie hypothesis was tested or remains unexplored.

```markdown
[AI | Coordinator | <runner ID>]
Model: <model ID or unknown> | Assignment: <review assignment ID>

## Human research review: <target and change>
Reviewer: <Approve / Consider / Reject> | Verified fitness: <n>/85
<What improved for which workload, and the most important limitation.>

### Technical approach
Before: <existing function, data structure, operation and best existing alternative>
After: <specific implementation change, lookup or update mechanism, ownership and lifetime>
Pixie: <classification and original hypothesis; exact component, header, operations and configuration, or none>
Evaluation: <what was measured, what was ruled out and why, what remains untested>
Costs: <construction, access complexity, storage per item, production lines and maintenance obligations>

### Experimental results
<Fixture, environment, trial count, units and timed boundaries.>
| Measurement | Baseline | Candidate | Relative change |
|---|---:|---:|---:|
| <operation> | <value> | <value> | <delta and direction> |

Separate component results from full workload results. If unmeasured, replace the table with the reason and evidence.

### Correctness and limitations
<Checks, regressions, representativeness, unresolved risks and what the reviewer reproduced versus audited.>

### Fitness assessment
| Dimension | Verified | Maximum |
|---|---:|---:|
| Benchmark evidence | ... | 25 |
| User-visible impact | ... | 20 |
| Ease of integration | ... | 10 |
| Maintenance | ... | 10 |
| Stars | ... | 10 |
| Recent activity | ... | 10 |
| Total | ... | 85 |

### Discussion
<Investigator's estimate and verified result, reviewer's objection, follow-up test, response and remaining disagreement.>

### Response to human feedback
<For reinvestigations only: link and restate the request, describe the additional experiment, answer it with evidence, identify remaining uncertainty and explain any change or lack of change in recommendation.>

### Human decision
Coordinator recommends: <action and reason>. <Alternative and what evidence would change the decision.>
Moving this issue into Integration authorizes public staging on the bot fork only. It does not approve an upstream PR.

### Evidence and time
<Research and independent review links, revision and restricted evidence IDs.>
Active: <duration> | Charge: <issue / exempt after first Integration entry> | Claim released: <UTC>
Allocated: <amount or run-funded> | Spent: <cumulative> | Remaining: <time or unset>
```

## Internal PR comments on GitHub

The Worker prepares the production PR within `@pixie-scout`'s public fork. Both comments below are public. Omit internal data, including Linear links, assignment IDs, private evidence references, scores and internal deliberations. Use public-safe signatures, not the Linear header.

In AI PR review, the independent reviewer posts a signed comment from the upstream maintainer's perspective. Recheck fixes and record the resolution against the current revision.

```text
Independent AI reviewer: <public signature> | Head/base: <SHAs>
Strongest reason upstream might reject this production patch: <specific risk or simpler alternative>
Checks and results: <correctness, compatibility, cost, benefit, tests and gaps>
Resolution: <changes needed / agreement with worker and why>
```

Only after agreement, the Coordinator posts the designated proposal comment on that internal PR. Follow [publishing.md](publishing.md) for the authoritative package ID and exact text boundaries. Keep the signature and package metadata outside the proposed text.

```markdown
Proposed upstream PR | AI Coordinator: <public signature>
Package ID: <ID>
Title: <exact upstream title>
Body:
<exact upstream body including change, measured benefit, workload and boundary,
limitations, reproduction steps, AI contribution and accountable human @Malkovsky>
```

## Integration and publication record in Linear

Use the AI signature and update the issue at each handoff. Verify scoped `@pixie-scout` access from Integration onward. Stop and record a blocker if verification fails.

```text
Issue/state: <ref, old -> new or unchanged> | Original upstream PR: <URL or none>
Human research review -> Integration: <verified human actor, event, UTC; public staging only>
Bot access: <verified identity, scope, UTC or blocker> | Policy: <link and compatibility>
Integration: <Worker, internal PR URL, target repo, head/base SHAs, tests and results>
AI PR review: <signed comment URL, objection, response, agreement or required fixes>
Human PR review: <Coordinator's designated comment URL and revision>
Package ID: <binds head/base, immutable evidence including limitations and exact upstream title/body>
Evidence: <versioned refs> | Waiting on us / maintainers: <counts and obligations>
GitHub review: <pending / changes requested / Approve, actor, URL, UTC, reviewed SHA, package ID>
Publisher preflight: <current approval and package verified, existing PR check or blocker>
Result: <held / verified upstream PR URL and revision> | Next: <owner and action>
Active: <duration> | Charge: exempt | Cumulative exempt: <time> | Claim released: <UTC>
```

Require an authenticated GitHub **Approve** review by `@Malkovsky` on the internal PR with the matching package ID in the review body. Neither a comment nor a Linear move suffices. Recheck immediately before submission. Changed package inputs require fresh approval. Stop on conflicting rules or uncertain results and reconcile upstream before retrying. Enter `Maintainer review` only after verifying and linking the upstream PR in Linear.

Record minor feedback, autonomous fixes and retests on the same issue. For substantial feedback, return to `Integration`, repeat both PR reviews and update the original upstream PR after fresh approval. Never replace it. Record the merge permalink before `Released`.

## Decision, digest and human request

```text
Decision log: <issue, actor, time, old -> new state or unchanged>
Evidence: <what changed>; reason: <measured negative / inconclusive / blocker / other>
Next: <owner, action, trigger>; Postponed blocker: <what must clear; only human resumes>
Upstream if applicable: <request, rejection/revisit condition, or verified merge link>
Notification: <routine digest / targeted human request / one exceptional alert; why>
```

```text
Private digest for <period/team>: <bounded searches completed, including empty results>
<issue> | <finding/decision> | <evidence> | <spent/remaining> | <next actor/action>
Open follow-ups: <PRs and who is waiting>; human decisions needed: <links or none>
```

```text
To <human handle>, privately: <issue/PR> needs <specific decision>.
Reason now: <maintainer awaiting answer or time-sensitive consequence>; evidence: <ref>
Options and cost: <A/B>; recommendation: <why>; until answered: <paused action>
Exceptional lead alert already sent? <check issue log; send at most once per lead>
```
