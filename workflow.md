# Scout workflow

Track each proposed improvement to a target repository from its first concrete lead to its upstream outcome. Start with a plausible Pixie application. If a simpler non-Pixie fix solves the same problem, pursue it on the same issue. This specification grants no live permissions. For offline onboarding, use a fixture and make no external writes.

## Lifecycle

See the [workflow diagram](README.md#workflow). Linear is authoritative for the issue's current state. Use exactly the eleven [states](#state-objectives) and record each [transition](#issue-transitions) there.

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
- **Unattended:** scheduled research requires the shared weekly budget. If missing or exhausted, skip new research. A duration in a scheduled prompt grants no spending authority.

Delegates inherit the run's authorization, never a new allowance. Both modes respect enrollment, applicable individual limits and human gates. Human-proposed projects and concrete instances need no separate allocation to qualify. AI-proposed projects always require explicit human time allocation, even during a manual run.

From the first authorized entry into **Integration**, all work on that issue is budget-exempt, including later rework in Research and repeat reviews. Missing or exhausted budgets do not block it. Assignment, ownership and execution rules still apply.

Publishing authorization follows the **operation**. Only GitHub writes require [publishing enrollment](operations.md#publishing-enrollment) and verified `@pixie-scout` access. Read-only inspection, AI review and coordination in Linear require no bot token at any stage. Hand off writes to an authorized publisher and wait for confirmation before recording them as complete. The human approves with their own account.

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

Measure active wall time from assignment start through handback. Include builds and benchmarks, exclude waits for human decisions, and count a delegation only once. The claim owner records one elapsed duration for the assignment, including delegated work. Independent assignments each report their own time. Charge discovery to the project and pre-Integration investigation and review to the issue. Never debit both. Track all exempt time separately in handoffs and issue totals. Preserve earlier charges and deduct exempt time from no budget.

Include one [handoff entry](templates.md#temporary-linear-claim-and-handback) with the findings for each completed or interrupted assignment. Check its unique ID before retrying a write. Reuse an existing entry rather than posting or counting it twice. Resume interrupted work under a new ID and count only new time. If elapsed time is unknown, flag it for reconciliation rather than guessing.

Keep the project description for the research question, scope and stopping conditions. Record claims, progress, findings and cumulative discovery totals only in signed project comments. Do not edit the project description during a run, even to clean up previous activity notes. For individual issues, update the budget summary in the issue description, preserving unrelated text.

Compute totals from budget commands and unique handoffs. Subtract cumulative chargeable time from the total allowance. Show overruns explicitly. Without an explicit limit, show `run-funded` and leave remaining time unset. The summary is a convenience, never an additional charge or authorization.

## Choosing the next work

Never automatically pick up **Human research review** or **Human PR review**, regardless of score, recommendation, available budget or time spent waiting. The accountable human owns the decision.

At the next pickup, prefer budgeted work over unbudgeted work, even a funded AI epic over an unfunded human direction. Otherwise prefer human directions. An AI-proposed epic waits for explicit human time allocation. Record the scope actually searched and report the result when a bounded search ends, even if it found nothing. An incidental concrete lead can enter Backlog immediately. It inherits neither its project's budget nor its priority.

Prioritize a human-selected issue. Otherwise prefer relevant maintainer feedback over no feedback. Within the run's authority, the Coordinator allocates bounded work using expected fitness, then verified evidence as it becomes available. A missing individual budget differs from an exhausted one. Do not renew an exhausted allocation yourself. Request an extension only when you can name the unanswered question, cost of the next test and decision it would inform. Continue with other eligible work if time permits.

## Manual integration

`Manual integration` is a Linear issue label. It changes who publishes and speaks for the contribution. The eleven states, review requirements and budget rules stay the same.

At intake and before prototyping, read the target's contribution guide, AI policy, PR template and applicable maintainer instructions. Check each activity separately: AI-assisted development, public staging, authorship of descriptions and replies, submission identity, disclosure and follow-up. Permission to use AI for code does not imply permission to submit AI-written text. Record the source permalink, relevant wording, date and practical restrictions in a signed Linear comment. Surface them in Human research review.

Apply `Manual integration` when the project requires human authorship, substantive human revision, personal submission or human communication, or disallows bot participation upstream. Agents and humans may add it. A human may also choose it without a policy requirement. Preserve other labels. Only a human may remove it. If the label is unavailable, record the restriction in Linear, notify the operator and follow the manual rules anyway.

Recheck the rules and labels before staging, submission and each follow-up. A new restriction stops queued automation immediately. Removing a label or approving a PR never overrides target rules or restores stale authorization. If unclear, pause the affected action for human clarification. Respect bans on AI-generated code and blocked accounts. If prior discussion is mandatory, use Postponed for human contact.

## State objectives

| State | Owner and objective |
|---|---|
| Backlog | Coordinator selects a concrete problem and a useful first test. |
| Research | Investigator answers the assigned question with reproducible evidence or records the blocker. |
| AI research review | Independent Reviewer tests objections and assesses the evidence. Coordinator records the outcome. |
| Human research review | Human decides whether to authorize public staging. |
| Integration | Worker prepares and tests a patch for an internal fork PR or private review when public staging is restricted. |
| AI PR review | Fresh independent Reviewer challenges the staged package with the Worker. |
| Human PR review | @Malkovsky approves the exact package for bot submission or personally submits a manual contribution. |
| Maintainer review | Integration owner follows the existing upstream PR to a decision. |
| Released | Preserve the merge evidence. No further work. |
| Postponed | Wait for explicit human resumption. |
| Dropped | Preserve the decision. No automatic pickup. |

## Issue transitions

Log the actor, evidence, next action and owner at each move. Routine moves go in the private digest. A targeted request goes to the human who must decide; it does not transfer publication authority. Apply the [integration gates](#integration-and-publication) below.

| From -> to | Who moves it | Evidence and next action | Notification |
| --- | --- | --- | --- |
| New -> Backlog | Scout or human | Deduplicated lead with source, target problem and plausible application. Estimate fitness and identify the first check. | Digest |
| Backlog -> Dropped or Postponed | Human triaging a lead, or scout recording a policy requiring prior discussion | Human may discard with a reason or defer with a revisit condition. For required prior discussion the scout postpones; only the human may initiate it. | Digest; alert once for a strong time-sensitive lead |
| Backlog -> Research | Assigned worker at score-based pickup, or human selecting an issue | Record claim, budget and test question. Check contribution and AI policies early; compare a private candidate against baseline. | Digest |
| Research -> Research | Worker | Record the gap and the discriminating test. If evidence is inconclusive, continue only within applicable limits or stop for allocation. | Digest; identify any allocation decision |
| Research -> Dropped | Human declining work or worker documenting an explicit upstream prohibition | Cite the decision or policy. This route excludes technical rejections and local execution restrictions. | Digest |
| Research -> AI research review | Worker | Hand off the exact candidate and evidence, or pinned evidence of a fundamental incompatibility, for independent assessment. | Digest |
| AI research review -> Dropped | Independent reviewer confirming a worker's proposed technical rejection | Apply the technical rejection rule below. Record the evidence, objection, response and revisit condition. | Digest |
| AI research review -> Research | Reviewer | Identify missing or invalid evidence and the bounded test needed. Review the revised evidence afresh. | Digest |
| AI research review -> Human research review | Coordinator after objection discussion | Post the [investigation summary](templates.md#human-research-review-summary). Preserve the reviewer's score, verdict and any disagreement. | Digest with decision needed and open follow-up load |
| Human research review -> Research | Human | Follow the [human-requested reinvestigation](#human-requested-reinvestigation) procedure. | Digest |
| Human research review -> Integration | **Accountable human only** | Verify the human actor and move in Linear. This authorizes public staging only, never upstream submission. | Digest with decision and open follow-up load |
| Integration -> AI PR review | Worker | Link the tested internal fork PR or permitted private patch, exact revision and evidence. | Digest |
| AI PR review -> Human PR review | Coordinator | After agreement, record the review summary and revision in Linear. Verify the bot submission package or provide the [manual handoff](publishing.md#manual-handoff). | Digest with decision needed and open follow-up load |
| AI PR review or Human PR review -> Integration | Coordinator | Record requested fixes or package changes. Repeat PR review before seeking fresh approval. | Digest |
| Human PR review -> Maintainer review | Publisher or Coordinator verifying human submission | Confirm the upstream PR or revision exists and record its URL in Linear. Only the human submits or updates a manual contribution. | Digest |
| Maintainer review -> Maintainer review | Integration owner | Retest minor fixes on the same contribution. Only the human publishes manual revisions and replies. Approval or a release tag alone leaves the issue here. | Digest |
| Maintainer review -> Integration | Integration owner | Substantial feedback requires staging and both PR reviews again. Retain the upstream PR. | Digest |
| Integration, either PR review or Maintainer review -> Research | Owner | Stop before pushing if evidence is invalidated. Record the gap and repeat the investigation gates. | Digest; request a human decision if benefit no longer holds |
| Any active state -> Postponed | Owner identifying an external blocker; human decides a requested Pixie feature | Record blocker, resolution condition and next human action. Required prior upstream discussion belongs to the human; the agent makes no advance contact. For a requested feature, record the corresponding Pixie issue if the human chooses postponement. | Digest; targeted request if a maintainer awaits a decision |
| Postponed -> Research | **Human only** | Record what resolved the blocker, owner and budget. Recheck evidence; prior publication approval does not carry forward. If a PR already exists, retain its link and never open a duplicate. | Digest |
| Postponed -> Maintainer review (existing open PR only) | **Human only** | Resume follow-up on the linked, verified open PR after its blocker is resolved. No new PR is authorized. | Digest |
| Human research review, Integration, either PR review or Maintainer review -> Dropped | Human deciding not to proceed, or integration owner recording explicit maintainer rejection | Record decision or rejection and whether there is reason to revisit. For a requested Pixie feature only the human chooses Postponed or Dropped as won't fix. | Digest; request the human choice when pending |
| Maintainer review -> Released | Integration owner | Verify upstream merged the PR. Record PR and merge permalink and close follow-up. | Digest |

## Integration and publication

Check [Manual integration](#manual-integration) first. On that path use the [manual handoff](publishing.md#manual-handoff) instead of the bot draft and approval procedure below. Both paths require independent technical review and preserve any existing upstream PR.

Keep prototypes private until the human staging move. The Worker opens or updates an internal GitHub PR with both branches in the public `@pixie-scout` fork. Keep unapproved revisions off any branch backing an open upstream PR. Respect contribution and AI policies and keep publishing credentials out of builds. No advance upstream contact.

Use a fresh skeptical Reviewer who did not prepare the integration. Check the actual diff, tests, upstream conventions, evidence and proposed claims. Keep AI discussion and verdicts in signed Linear comments. As the Worker revises the patch, update the internal PR title and body to match. Resolve objections before advancing. The Coordinator makes the final editorial pass. The internal PR previews exactly what upstream will receive.

After entry into Human PR review, accept [unconditional approval](publishing.md#submission-approval) from @Malkovsky on the internal GitHub PR by ordinary comment or native **Approve** review. The Coordinator links the decision to the current package ID in Linear. A Linear move, Linear comment or AI recommendation cannot substitute. Stay in Human PR review until the upstream PR is verified or the decision routes the issue elsewhere.

Use [publishing.md](publishing.md) for package contents, snapshot checks and retries. Immediately before publishing, reverify the approval against the immutable target, base, patch, evidence and PR text. Stop on uncertainty. Any package change cancels approval: show the delta and repeat PR review, or return to Research if evidence no longer holds. Metadata-only changes do not cancel approval.

Preserve the upstream PR and its link through every return, postponement and retry. Check the target and bot branch before opening or retrying. Update an existing PR, never create a duplicate. Reconcile ambiguous results before proceeding. If the measured benefit no longer holds, compare old and new results and ask the human before pushing.

## Research entry

Before claiming, read the latest transition into Research, the related comments and the previous handoff. Carry the entry reason forward when resuming an interrupted assignment. If it is unclear why the issue returned, ask for clarification before running experiments.

| Previous state | Question to resolve |
|---|---|
| Backlog | Does the proposed change improve the target workload? |
| AI research review | What missing test or evidence did the Reviewer identify? |
| Human research review | What additional question did the human ask? |
| Postponed | What blocker was resolved and which evidence is still valid? |
| Dropped | Which assumption did the operator explicitly authorize rechecking? |
| Integration, either PR review or Maintainer review | What invalidated the evidence and what needs retesting? |

## Human-requested reinvestigation

**Trigger:** The human leaves an ordinary comment describing the question, then moves the issue from Human research review to Research. The comment sets scope. The human move authorizes the return. A comment alone leaves the issue in Human research review. Neither action authorizes publication or resets time limits.

1. **Coordinator:** Verify the human transition and identify the associated request from this review cycle. If authorship, request or scope is unclear, hold work and ask for clarification. Link the request and previous review in the assignment. Prioritize it over ordinary autonomous investigations at the next eligible pickup, subject to ownership, budget and execution permissions.
2. **Investigator:** Acknowledge the question in the signed claim. Keep the same issue, previous conclusions, artifacts and cumulative time. Use a new assignment ID. Reuse valid evidence and rerun only what the requested comparison requires. If blocked, record the missing test, required resources and next owner, release the claim and stay in Research.
3. **Independent Reviewer:** Once evidence is ready, use a fresh AI research review. Assess the neutral question and evidence blind first. After recording the blind assessment, check the answer against the original comment. Return unanswered material questions to Research with the missing test. A measured negative can answer the question.
4. **Coordinator:** Include [Response to human feedback](templates.md#human-research-review-summary) in the signed summary. Return the decision to Human research review under the normal transition rules. Keep the request attached across any additional review rounds.

## Independent review

In Research, pin the baseline and exact candidate. Record the workload, environment, commands, metric, timed boundary and repeat results for both, plus correctness checks and trade-offs. Distinguish a measured loss from an experiment that could not answer the question.

**AI research review** is a distinct started stage. Give a fresh reviewer who did not author the work the exact patch, source evidence and reproduction details. Keep the worker's estimate and conclusions hidden until the reviewer records an independent score and strongest objection. Test the objection, then compare assessments and discuss the result with the worker. Record the test, worker response, final score and unresolved disagreements. Stay in AI research review while discussion is incomplete. Missing evidence needed to judge the claim sends the issue back to Research.

Record **Recommendation** separately from fitness and state: **Approve**, **Consider** or **Reject**, with reasons. A verdict alone never closes an issue or authorizes publication. Send completed research reviews to Human research review unless the [technical rejection rule](#technical-rejections) applies.

## Technical rejections

Discovery can filter weak candidates before filing. Once investigation starts, a worker may propose but never finalize a technical rejection. A performance rejection requires a fair measured comparison on the relevant workload. Use existing alternatives as baselines. A benchmark can be omitted only when pinned evidence establishes a fundamental incompatibility with a required behavior across plausible approaches. Explain why measurement could not change that conclusion.

After the blind pass, the independent reviewer must make the strongest case for continuing. Test whether the evidence rules out the opportunity or only one implementation. Only a documented rejection proposed by the worker and independently confirmed after this exchange can move directly from AI research review to Dropped. Return a viable alternative or missing experiment to Research. Send a well-evidenced disagreement about trade-offs to Human research review.

Unverified isolation, missing permission, build failure, exhausted budget and inconclusive measurements are not negative results. Keep the issue in Research with the blocker, next test and required resources. Release the claim. A low score can change priority, never substitute for evidence.

## Notifications

Use a private digest for routine results and decisions. Include the issue or search, result (including zero leads), state, owner, next action, decision needed and remaining budget. Show current open PR follow-up load when presenting publication choices; it is context, not a cap. Send at most one standalone alert per exceptional lead, and only when acting before the next digest matters. Record why it was urgent and that the alert was sent. When a maintainer is waiting on a human, send that human a targeted request with the PR, options and consequence of waiting. Silence neither authorizes a PR nor resumes work.
