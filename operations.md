# Runner operations

These instructions rely on a trusted runner and an operator-approved profile. They cannot enforce access control. Use the [workflow](workflow.md) for decisions and [publishing rules](publishing.md) for execution and upstream access. Neither enrollment nor a command authorizes publication.

## Client support

Open the repository root. Codex, OpenCode and Pi can read `AGENTS.md` as project instructions. Claude Code imports it through `CLAUDE.md`. If automatic loading is disabled, explicitly ask the agent to read both `AGENTS.md` and `operations.md`.

The slash forms below are shorthand for the Markdown prompts in [commands/](commands/). Ask the agent to read the file and supply any arguments in the same message. See the [plain-text examples](README.md#run-scout). No native slash command registration is required.

Do not assume a client offers Linear tools, a model catalog or subagents. If delegation is unavailable, defer orchestration. An operator can assign Work directly to an enrolled runner. For independent review, a coordinator must deliver the unscored packet to a separate fresh session.

## Handbook freshness

Once per top-level Scout session, before enrollment or work, check the Scout checkout, never the target repository or pinned `ai_for_cpp` reference. Record `git rev-parse HEAD` and check `git status --short --branch` for local edits. For an offline rehearsal, skip network access.

When permitted, compare HEAD with `git ls-remote origin refs/heads/main`. If the hashes differ, use `git fetch origin main` and `git rev-list --left-right --count HEAD...FETCH_HEAD` to distinguish local-only from upstream-only commits. If the check fails, note that freshness is unverified and continue locally.

If clean `main` is only behind, recommend `git pull --ff-only origin main` before work. Do not update without approval. Report local edits, divergence or a different branch without switching, resetting, stashing or overwriting anything. A skipped update does not block work.

After an update, re-read `AGENTS.md`, this file and the applicable workflow, roles and templates before dispatch. Record the resulting Scout commit and whether local edits apply in each assignment. Give delegates the same instructions, including relevant local edits. Do not change handbook versions during an assignment.

## Enroll

`/enroll` configures one installation. Use `~/.config/pixie-scout/<runner-id>.md` outside the checkout, with a unique name per client and installation. If several profiles could apply, ask the operator which one matches. Never reuse another installation's enrollment.

1. Inspect the current client, environment, available tools, model catalog and supported reasoning variants. Use read-only checks for Linear team `PIX`, public GitHub access and isolation capabilities. Never print secrets, test writes, execute target code or change permissions. Mark anything you cannot verify as unknown.
2. Check for the optional [ai_for_cpp reference](cpp.md) in an operator-provided checkout or a sibling of the directory containing the Scout workspace (`../../ai_for_cpp` from this checkout). Verify the pinned commit locally. If unavailable, propose the pinned online reference when network access is allowed, otherwise use target-native guidance. Do not install anything.
3. Ask about [execution](#execution-decision) and [optional publishing](#publishing-enrollment) separately before presenting the proposed profile. Ask the operator to choose the allowed provider/model/variant combinations, preferred order, roles and limits. List changes on re-enrollment. No implicit approval of paid alternatives.
4. Wait for explicit approval of the complete record before creating or replacing it. Save only the approved record locally, confirm the path and exit. If saving fails, report that enrollment did not complete. Do not post the profile to Linear. The operator can revoke it by marking it revoked or removing it.

```text
Runner ID / client / host / operator / approval date / active or revoked:
Observed capabilities, including unverified items:
ai_for_cpp source: <local path or online + commit, or unavailable>
Linear workspace, team and permitted read/write actions:
Allowed roles, delegation and checkout permissions:
Execution mode: <bubblewrap / docker / operator-managed / static-only>
Boundary: <environment, configuration, date, probe results or operator confirmation, limits>
Target execution: <disabled / explicitly approved actions and scope>
Publishing: <disabled / enabled; allowed operations and nonsecret credential reference>
If enabled: <verified GitHub login, check date, token expiry and permission limits>
Approved pool in preference order (one row per combination):
  provider | model ID | reasoning variant | fast or strong | cost constraints
Other spending limits / expiry if any:
```

### Execution decision

During enrollment and re-enrollment, ask **How should this runner execute third-party code?** Present all four options and wait for a choice. Do not infer consent from installed tools or an investigator role.

| Choice | Enrollment action |
|---|---|
| Bubblewrap (recommended on compatible Linux/WSL hosts) | With consent, run `bash probe-bwrap.sh` from Scout. Review the [probe limits](publishing.md#execution-checks) and proposed build mounts. |
| Docker | With consent, verify an operator-approved local toolchain image and its container settings using the [execution checks](publishing.md#execution-checks). Do not pull images or install tools implicitly. |
| Operator-managed security | Ask the operator to name the environment and explicitly confirm: “I take responsibility for isolating third-party builds in this environment and keeping host data and credentials out of reach.” Record the confirmation and scope as operator-attested, not independently verified. No additional sandbox probe is required. |
| Static-only | Permit source analysis, discovery and evidence review only. No target configuration, compilation, tests or benchmarks. |

For any execution mode other than static-only, report the boundary and its limitations, then explicitly ask which configure, build, test and benchmark actions the operator authorizes. Record the answer separately. An absent answer, failed check or missing attestation leaves execution disabled. Offer another choice or defer setup; never silently fall back to host execution. Reconfirm if the environment changes. Existing profiles remain restricted until re-enrolled. No choice changes publishing permissions.

### Publishing enrollment

Ask **Enable GitHub writes on this runner for Integration and PR work?** Default to disabled, including when a profile omits this field. If declined, skip token setup and continue enrollment. Research, read-only PR review and Linear coordination require no bot token.

If the operator opts in, guide them through these steps:

1. Sign in as `@pixie-scout` and [generate a classic personal access token](https://github.com/settings/tokens/new) with `public_repo` only. Name it for the installation and set an expiry. GitHub [lists a limitation](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#fine-grained-personal-access-tokens-limitations) for fine-grained tokens contributing to public repositories where the bot is not a member.
2. Ask the operator to enter the token directly into a local credential manager or an owner-only file outside checkouts and build mounts. Use a hidden prompt, never chat or a command line containing the secret. Ask for the credential reference and confirmation that setup is complete.
3. Use the [publishing credential rules](publishing.md#publisher-boundary) for a read-only identity check. Require `pixie-scout`. Check the declared permissions for fork, branch and PR operations. Identity alone does not prove write access. Never test with a write during enrollment.
4. Include the permitted operations in the profile for explicit approval. If setup is incomplete or verification fails, leave publishing disabled and continue research enrollment. No separate OS user, sudo or service is required.

On Linux or WSL, the operator can run `python3 enroll-publisher.py kilo-wsl-desktop` from the handbook root for steps 1 through 3. Replace the example runner ID as needed. The [helper](enroll-publisher.py) verifies the login and scope before asking to save or replace `~/.config/pixie-scout/<runner-id>.token`. This is a plaintext file readable by processes under the same user. Run `python3 enroll-publisher.py kilo-wsl-desktop --check` to verify it without saving. Neither command changes the runner profile or the default GitHub login.

## Orchestrate

`/orchestrate` runs at most **one bounded assignment in one stage**. Each review is a separate assignment. A bounded search on a project also counts as one assignment.

`/orchestrate 30m` or `/orchestrate 4h` accepts one positive whole number followed by `m` or `h`. Reject other arguments before claiming work. Record the start time. Check elapsed wall time before each new dispatch, including after selection. At or beyond the limit, exit. Never interrupt an assignment because this timer expired. The timer does not extend an allocation or override a stop condition.

1. Check the active local profile and identify the [source of work authorization](workflow.md#work-authorization). An explicit operator invocation designates this enrolled runner as Coordinator for the run, unless another is active. Inspect the board, relevant comments, claims, feedback, budget and handoffs. Check required statuses by name. Don't invent a missing state or change team settings.
2. Select one eligible assignment. Skip human-owned work, active claims, unresolved blockers, both human decision queues, Postponed, Dropped and Released. A publisher may reconcile a recorded GitHub decision without taking the human's turn. Include pending decisions in the brief. If nothing qualifies, report why and exit without polling.
3. Select an approved model and delegate a bounded [role brief](roles.md) with scope, budget, stop condition and expected output. Use the claim procedure below. For an issue follow Work. For a project use the scout role and record activity only in signed project comments. Keep the coordinator responsible for board updates when the delegate must be blind.
4. Collect results, check evidence, log the handback and release the claim. Report what changed, spending, the next owner and outstanding decisions. Stop after one assignment by default. In timed mode refresh the board between assignments. Do not repeatedly dispatch a failed or blocked assignment without new evidence.

## Work

`/work PIX-42 [investigate|review|integrate|maintain]` handles one issue only. Validate the `PIX-` identifier and positive issue number before lookup. Reject extra arguments. A manual selection may prioritize this issue but cannot skip a gate. Infer the role from status when omitted. If a requested role conflicts with the state, explain and stop without mutation.

| State | Action |
|---|---|
| Backlog or Research | `investigate`: check the [entry reason](workflow.md#research-entry) and [work authorization](workflow.md#work-authorization) before claiming. Hand off a complete experiment to AI research review. |
| AI research review | `review`: coordinate the blind pass, worker response and final recommendation. Apply the [technical rejection rule](workflow.md#technical-rejections). |
| Integration | `integrate`: verify the human transition and target policy. Stage in the bot's fork only if permitted. Otherwise keep the patch private. |
| AI PR review | `review`: challenge the patch and policy interpretation in Linear. After agreement the Coordinator prepares the [manual handoff](publishing.md#manual-handoff) or finalizes the bot draft through the publisher. |
| Human PR review | Wait for the human. For [Manual integration](workflow.md#manual-integration), verify the human's actual submission instead of dispatching a publisher. Otherwise follow the [GitHub decision](publishing.md#submission-approval). |
| Maintainer review | `maintain`: follow the existing upstream PR and record the outcome in Linear. |
| Human research review, Postponed, Dropped, Released or unknown | Report the pending decision, blocker or disposition. Do not claim or advance. |

Use a **different, fresh session** for each independent review. Prefer a different approved model family when available. For research review give only the unscored packet, rubric and scope, never the scored description or previous conclusions. Save the blind assessment before discussion. For PR review provide the actual diff, tests and upstream conventions. Preserve disagreements. If independent review is unavailable, defer.

## Dispatch and claims

Match execution requirements to the runner before claiming. Skip execution-only assignments on static-only runners. If an investigation reaches that boundary, keep it in Research, record the missing test and required capability, and release the claim. Route it to a capable enrolled runner when available. Skip repeat pickup by runners with the same blocker.

For both direct and orchestrated work, reconcile [Linear time accounting](workflow.md#linear-time-accounting) before pickup. Assign a unique ID at claim time. On completion or interruption, include active time in the results comment. For projects, include cumulative discovery totals in that same comment and leave the description unchanged. For issues, refresh the description summary. Delegates report time to the owner rather than posting separate charges.

Check permissions before every dispatch. Require research allocations only before first entry into Integration. From that entry, record exempt time even on rework. Require verified publisher access for GitHub writes only. If unavailable, hand off the write without advancing the issue. Delegate tests to a separate execution environment with no bot credential. Use fast models for routine checks and stronger ones for ambiguous experiments and skeptical review. Respect approved models and costs. If no approved option is available, defer.

Use one active Coordinator. Other enrolled runners may take explicit human assignments on noncompeting items. Record a temporary [assignment](templates.md) on the Linear issue or project, separate from its status. Check the latest claim before and after recording yours. Linear edits are not atomic locks. If claims conflict, stop and ask the operator to resolve ownership. A delegate works under the same assignment, not a rival claim.

Record meaningful progress with UTC timestamps. An old timestamp is a reason to check the last handoff, artifacts and runner activity, never proof of abandonment. Confirm release or obtain human reassignment before recovering. Recheck ownership before each write. On takeover, yield immediately. On completion or interruption, record evidence references, costs, unresolved questions and next action, then close your own claim. Keep the history.
