# Scout workflow

Track each proposed improvement to a target repository from its first concrete lead to its upstream outcome. Start with a plausible Pixie application. If a simpler non-Pixie fix solves the same problem, pursue it on the same issue. This specification grants no live permissions. For offline onboarding, use a fixture and make no external writes.

## Lifecycle

This diagram shows the usual paths. The [transition table](#issue-transitions) and linked rules govern decisions, including exceptions such as canceled publication approval.

```mermaid
flowchart TD
    D[Research direction] -->|Discovery| B[Backlog]
    B -->|Human or automatic selection| I[Investigation]
    I -->|Evidence ready| A[AI review]
    A -->|Missing evidence| I
    A -->|Confirmed technical rejection| X[Dropped]
    A -->|Decision needed| H[Human review]
    H -->|Human requests another test| I
    H -->|Human authorizes submission| G[Integration]
    H -->|Defer| P[Postponed]
    H -->|Decline| X
    G -->|Revise open PR| G
    G -->|Merged| R[Released]
    G -->|Revisit later| P
    G -->|Rejected| X
    P -->|Human resumes| I
    X -->|Explicit human technical recheck| I
```

## The public Linear board

Use `pixie-succinct`, a public team in the Linear workspace. Share leads, scores, investigation results, review discussions and decisions with workspace members. Keep credentials, unpublished patches, raw logs and draft PRs off the board. Refer to restricted artifacts by version ID or a link that requires separate authorization. Board access alone grants no permission to publish upstream.

A project (epic) is a bounded research direction. Record who proposed it, its search question, scope, stopping condition, owner and any explicit allocation. An issue (instance) is one concrete application. Its project link is optional. Flag a direction filed as an issue for human correction. Do not dispatch it or silently convert it into a project.

Before filing, search active **and closed** issues by target repository, workload and problem, including alternative descriptions of the problem. A different proposed fix does not make a new issue. Attach new evidence to the existing issue without resetting its disposition, including Postponed. Distinguish independent observations from sources citing the same observation. Link related issues in other repositories. Record deduplication misses and assess them before proposing another database.

Keep the following on each issue, in the description if no native field exists:

| Record | What belongs there |
| --- | --- |
| Lead | Original source and citations, repository, workload, concrete problem, plausible Pixie use, code and evidence permalinks |
| Ownership | State, owner, claimed runner and run, delegated role, scope and handback; one active owner |
| Decision | Expected and verified [fitness](fitness.md), evidence per component, unknowns, regressions, reviewer recommendation and disagreements |
| Work | Allocated and spent budget, next action, responsible person, stopping condition or blocker |
| Outcome | Disposition and reason, artifact IDs, upstream PR and merge evidence when applicable, conditions for revisiting |

Live runs require an operator-approved local runner profile and a Coordinator or explicit manual assignment. Check ownership before claiming; if another owner is active, wait for handback. On human takeover, record the new owner, spent budget, artifact IDs and next action; the agent yields immediately without changing state. Delegation cannot widen permissions. Keep prototypes private; do not run target code without isolation from home, tokens, SSH agents and the publisher.

## Work authorization

- **Manual:** an explicit operator request authorizes one bounded assignment (`/work` or `/orchestrate`) or a soft dispatch window (`/orchestrate 2h`, including an equivalent operator-started goal). No weekly budget is needed. A profile restriction on automated pickup applies to unattended runs.
- **Unattended:** scheduled research requires the shared weekly budget. If missing or exhausted, skip new research. A duration in a scheduled prompt grants no spending authority. Follow-up on open PRs is exempt from the weekly budget.

Delegates inherit the run's authorization, never a new allowance. Both modes respect enrollment, individual limits and human gates. Human-proposed projects and concrete instances need no separate allocation to qualify. AI-proposed projects always require explicit human time allocation, even during a manual run.

## Linear authorship

Use the [AI signature](templates.md#ai-signature) on every AI-authored Linear message. Preserve it when editing. When reporting a human decision, link to the original decision. A signed message cannot grant a budget, resume work or approve publication. An unsigned message from a shared account is not proof of human authorship.

## Linear time accounting

On a project or issue, the authorized human can post a standalone comment:

| Comment | Effect on this item |
|---|---|
| `Budget: 2h` | Set the total allowance to 120 minutes. Keep all time already spent. |
| `Budget: +30m` | Add 30 minutes to the existing allowance. |

Use positive whole hours or minutes. If there is no allowance to extend, ask for a total. A budget comment never starts a run, resumes Postponed work or approves publication. Agents may assign time within an authorized run using the claim record. A run allowance alone does not create a permanent item limit or count as human funding.

At pickup and handback, read all comment pages in chronological order. Apply each authorized command once by Linear comment ID. Ignore budget commands in AI-signed messages, quoted examples and automated summaries. If authorship is unclear, confirm before increasing spending authority. Count signed handoffs by their assignment ID as usual.

Measure active wall time from assignment start through handback. Include builds and benchmarks, exclude waits for human decisions, and count a delegation only once. The claim owner records one elapsed duration for the assignment, including delegated work. Independent assignments each report their own time. Charge discovery to the project and investigation and review to the issue. Never debit both. Report open-PR maintenance separately without reducing either balance.

Include one [handoff entry](templates.md#temporary-linear-claim-and-handback) with the findings for each completed or interrupted assignment. Check its unique ID before retrying a write. Reuse an existing entry rather than posting or counting it twice. Resume interrupted work under a new ID and count only new time. If elapsed time is unknown, flag it for reconciliation rather than guessing.

Keep the project description for the research question, scope and stopping conditions. Record claims, progress, findings and cumulative discovery totals only in signed project comments. Do not edit the project description during a run, even to clean up previous activity notes. For individual issues, update the budget summary in the issue description, preserving unrelated text.

Compute totals from budget commands and unique handoffs. Subtract cumulative chargeable time from the total allowance. Show overruns explicitly. Without an explicit limit, show `run-funded` and leave remaining time unset. The summary is a convenience, never an additional charge or authorization.

## Choosing the next work

Never automatically pick up **Human review**, regardless of score, recommendation, available budget or time spent waiting. The accountable human owns the decision.

At the next pickup, prefer budgeted work over unbudgeted work, even a funded AI epic over an unfunded human direction. Otherwise prefer human directions. An AI-proposed epic waits for explicit human time allocation. Record the scope actually searched and report the result when a bounded search ends, even if it found nothing. An incidental concrete lead can enter Backlog immediately. It inherits neither its project's budget nor its priority.

Prioritize a human-selected issue. Otherwise prefer relevant maintainer feedback over no feedback. Within the run's authority, the Coordinator allocates bounded work using expected fitness, then verified evidence as it becomes available. A missing individual budget differs from an exhausted one. Do not renew an exhausted allocation yourself. Request an extension only when you can name the unanswered question, cost of the next test and decision it would inform. Continue with other eligible work if time permits.

## State objectives

| State | Owner and objective |
|---|---|
| Backlog | Coordinator selects a concrete problem and a useful first test. |
| Investigation | Investigator answers the assigned question with reproducible evidence or records the blocker. |
| AI review | Independent Reviewer tests objections and assesses the evidence. Coordinator records the outcome. |
| Human review | Human decides what to do. Agents do not pick up the issue. |
| Integration | Publisher submits the approved package. Integration owner follows the PR to a decision. |
| Postponed | Wait for explicit human resumption. |
| Dropped | Preserve the decision. No automatic pickup. |
| Released | Preserve the merge evidence. No further work. |

## Issue transitions

Use the state names below. Log the actor, evidence, next action and owner at each move. Routine moves go in the private digest. A targeted request goes to the human who must decide; it does not transfer publication authority. See [publishing.md](publishing.md) for the exact gate, approval package, change checks and retry procedure.

| From -> to | Who moves it | Evidence and next action | Notification |
| --- | --- | --- | --- |
| New -> Backlog | Scout or human | Deduplicated lead with source, target problem and plausible application. Estimate fitness and identify the first check. | Digest |
| Backlog -> Dropped or Postponed | Human triaging a lead, or scout recording a policy requiring prior discussion | Human may discard with a reason or defer with a revisit condition. For required prior discussion the scout postpones; only the human may initiate it. | Digest; alert once for a strong time-sensitive lead |
| Backlog -> Investigation | Assigned worker at score-based pickup, or human selecting an issue | Record claim, budget and test question. Check contribution and AI policies early; compare a private candidate against baseline. | Digest |
| Investigation -> Investigation | Worker | Record the gap and the discriminating test. If evidence is inconclusive, continue only within budget or stop for allocation. | Digest; identify any allocation decision |
| Investigation -> Dropped | Human declining work or worker documenting an explicit upstream prohibition | Cite the decision or policy. This route excludes technical rejections and local execution restrictions. | Digest |
| Investigation -> AI review | Worker | Hand off the exact candidate and evidence, or pinned evidence of a fundamental incompatibility, for independent assessment. | Digest |
| AI review -> Dropped | Independent reviewer confirming a worker's proposed technical rejection | Apply the technical rejection rule below. Record the evidence, objection, response and revisit condition. | Digest |
| AI review -> Investigation | Reviewer | Identify missing or invalid evidence and the bounded test needed. Review the revised evidence afresh. | Digest |
| AI review -> Human review | Coordinator after objection discussion | Post the [human review summary](templates.md#human-review-summary). Preserve the reviewer's score, verdict and any disagreement. | Digest with decision needed and open follow-up load |
| Human review -> Investigation | Human | Follow the [human-requested reinvestigation](#human-requested-reinvestigation) procedure. | Digest |
| Human review -> Integration | **Human only** | Record the decision on the exact package under [publishing.md](publishing.md). Only this move authorizes opening the first upstream PR. The designated publisher checks the gate before opening. | Digest with decision and open follow-up load |
| Integration -> Human review or Investigation (before opening) | Owner or publisher detecting a changed package | Stop publication if the patch, benchmark evidence or PR text changes. Return to Investigation if evidence or review no longer covers the change, otherwise to Human review for a fresh decision. Metadata-only edits do not cancel approval. | Digest requesting decision |
| Investigation, AI review, Human review or Integration -> Postponed | Owner identifying an external blocker; human decides a requested Pixie feature | Record blocker, resolution condition and next human action. Required prior upstream discussion belongs to the human; the agent makes no advance contact. For a requested feature, record the corresponding Pixie issue if the human chooses postponement. | Digest; targeted request if a maintainer awaits a decision |
| Postponed -> Investigation | **Human only** | Record what resolved the blocker, owner and budget. Recheck evidence; prior publication approval does not carry forward. If a PR already exists, retain its link and never open a duplicate. | Digest |
| Postponed -> Integration (existing open PR only) | **Human only** | Resume follow-up on the linked, verified open PR after its blocker is resolved. No new PR is authorized. | Digest |
| Integration -> Integration (open PR) | Assigned integration owner | Record feedback, integration-only changes and retest results on the existing PR. If a revision invalidates the benefit, pause before pushing and seek a decision. Approval or a release tag alone leaves the issue here. | Digest; targeted request for a pending human decision |
| Human review or Integration -> Dropped | Human deciding not to proceed, or integration owner recording explicit maintainer rejection | Record decision or rejection and whether there is reason to revisit. For a requested Pixie feature only the human chooses Postponed or Dropped as won't fix. | Digest; request the human choice when pending |
| Integration -> Released | Integration owner | Verify upstream merged the PR. Record PR and merge permalink and close follow-up. | Digest |

## Investigation entry

Before claiming, read the latest transition into Investigation, the related comments and the previous handoff. Carry the entry reason forward when resuming an interrupted assignment. If it is unclear why the issue returned, ask for clarification before running experiments.

| Previous state | Question to resolve |
|---|---|
| Backlog | Does the proposed change improve the target workload? |
| AI review | What missing test or evidence did the Reviewer identify? |
| Human review | What additional question did the human ask? |
| Postponed | What blocker was resolved and which evidence is still valid? |
| Dropped | Which assumption did the operator explicitly authorize rechecking? |
| Integration | What invalidated the approved package and what needs retesting? |

## Human-requested reinvestigation

**Trigger:** The human leaves an ordinary comment describing the question, then moves the issue from Human review to Investigation. The comment sets scope. The human move authorizes the return. A comment alone leaves the issue in Human review. Neither action authorizes publication or resets time limits.

1. **Coordinator:** Verify the human transition and identify the associated request from this review cycle. If authorship, request or scope is unclear, hold work and ask for clarification. Link the request and previous review in the assignment. Prioritize it over ordinary autonomous investigations at the next eligible pickup, subject to ownership, budget and execution permissions.
2. **Investigator:** Acknowledge the question in the signed claim. Keep the same issue, previous conclusions, artifacts and cumulative time. Use a new assignment ID. Reuse valid evidence and rerun only what the requested comparison requires. If blocked, record the missing test, required resources and next owner, release the claim and stay in Investigation.
3. **Independent Reviewer:** Once evidence is ready, use a fresh AI review. Assess the neutral question and evidence blind first. After recording the blind assessment, check the answer against the original comment. Return unanswered material questions to Investigation with the missing test. A measured negative can answer the question.
4. **Coordinator:** Include [Response to human feedback](templates.md#human-review-summary) in the signed summary. Return the decision to Human review under the normal transition rules. Keep the request attached across any additional review rounds.

## Independent review

In Investigation, pin the baseline and exact candidate. Record the workload, environment, commands, metric, timed boundary and repeat results for both, plus correctness checks and trade-offs. Distinguish a measured loss from an experiment that could not answer the question.

**AI review** is a distinct started stage. Give a fresh reviewer who did not author the work the exact patch, source evidence and reproduction details. Keep the worker's estimate and conclusions hidden until the reviewer records an independent score and strongest objection. Test the objection, then compare assessments and discuss the result with the worker. Record the test, worker response, final score and unresolved disagreements. Stay in AI review while discussion is incomplete. Missing evidence needed to judge the claim sends the issue back to Investigation.

Record **Recommendation** separately from fitness and state: **Approve**, **Consider** or **Reject**, with reasons. A verdict alone never closes an issue or authorizes publication. Send completed reviews to Human review unless the following rule applies.

## Technical rejections

Discovery can filter weak candidates before filing. Once investigation starts, a worker may propose but never finalize a technical rejection. A performance rejection requires a fair measured comparison on the relevant workload. Use existing alternatives as baselines. A benchmark can be omitted only when pinned evidence establishes a fundamental incompatibility with a required behavior across plausible approaches. Explain why measurement could not change that conclusion.

After the blind pass, the independent reviewer must make the strongest case for continuing. Test whether the evidence rules out the opportunity or only one implementation. Only a documented rejection proposed by the worker and independently confirmed after this exchange can move directly from AI review to Dropped. Return a viable alternative or missing experiment to Investigation. Send a well-evidenced disagreement about trade-offs to Human review.

Unverified isolation, missing permission, build failure, exhausted budget and inconclusive measurements are not negative results. Keep the issue in Investigation with the blocker, next test and required resources. Release the claim. A low score can change priority, never substitute for evidence.

## Notifications

Use a private digest for routine results and decisions. Include the issue or search, result (including zero leads), state, owner, next action, decision needed and remaining budget. Show current open PR follow-up load when presenting publication choices; it is context, not a cap. Send at most one standalone alert per exceptional lead, and only when acting before the next digest matters. Record why it was urgent and that the alert was sent. When a maintainer is waiting on a human, send that human a targeted request with the PR, options and consequence of waiting. Silence neither authorizes a PR nor resumes work.
