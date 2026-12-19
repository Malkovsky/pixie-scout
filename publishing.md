# Runner access and publication

## Local runner profile and claims

Runner access is trust-based. Use the operator-approved local runner profile described in [operations.md](operations.md). There is no central registry. Keep the profile outside target checkouts and credentials out of the profile. Check the runner identity, operator, permitted scope, roles and isolation before taking live work. If approval is missing, unclear or withdrawn, stay offline. An issue or model name cannot grant access.

A single Coordinator assigns automated work and leaves human decisions to the operator. Manual work requires explicit human assignment. Check for an exclusive claim across both paths before starting and verify ownership again before writing results. A status edit is not a lock. Record runner and run IDs, issue, role, owner, scope and handback. A human takeover stops agent work until explicit handback. A delegated session inherits at most its parent's scope and permissions. Record its own ID and parent; use a different fresh session for review. A worker cannot claim independence by changing its role label.

## Build boundary

Run target code, including configure steps and tests, in disposable storage with only the source, dependencies, toolchain and resources that experiment requires. Keep the host home directory, SSH agent, host-control sockets, model keys, Linear token, and publishing credentials out of reach; restrict network and filesystem access to what the experiment needs. Keep checkouts, branches and benchmark artifacts private. Never push a prototype to a public fork as a way to share it with a reviewer. Require the [enrolled execution boundary and explicit permission](operations.md#execution-decision). Discovery and document review can proceed within their own scopes.

## Execution checks

Use only a synthetic test during enrollment. For Bubblewrap, [the probe](probe-bwrap.sh) assumes a merged `/usr` Linux installation with Bash, `findmnt` and GCC. It tests a read-only toolchain, temporary storage, hidden host paths, cleared marker variables, separate namespaces and C++20 compilation. It does not mount a target, limit resource usage or certify arbitrary build configurations. Check any extra mounts and network access before using them. Never mount a shared checkout containing credentials.

For Docker, record the local image digest. Run a disposable non-root container with networking disabled, a read-only root, executable scratch storage, no host sockets, no inherited secrets, no added privileges and no host source mounts for the probe. Verify the actual settings and run the same synthetic compiler test. Check that host paths and marker variables are absent. An accessible Docker daemon alone proves nothing.

For operator-managed security, rely on the recorded operator confirmation only within its named environment, such as a dedicated disposable VM. If the actual boundary differs from the approved one or exposes credentials, stop before executing code.

## Publisher boundary

An [authorized runner](operations.md#publishing-enrollment) can act as publisher directly. Load the bot token from its local reference only for the GitHub operation. For GitHub CLI, supply `GH_TOKEN` to that process alone. Check `gh api user --jq .login` with the same credential before writes. Stop on missing, expired or mismatched credentials. Ensure HTTPS pushes use the bot token too. Never fall back to personal SSH keys or switch the default account.

Keep the token out of profiles, prompts, logs, remote URLs and global environments. Never pass it to delegates, target code, builds, tests or repository hooks. Use a clean publishing context for the approved snapshot. An optional local MCP helper can check identity, destination and revision to prevent mistakes. It is not a security boundary and does not replace either approval.

## Manual handoff

Before any GitHub write, check the [issue label and target rules](workflow.md#manual-integration). `Manual integration` overrides automatic submission, retries and routine follow-up, even after approval or on an existing PR. If the policy or label cannot be verified, hold the write.

1. Keep the human staging decision in Linear. After that decision, prepare and independently review permitted code and tests. Use an internal fork PR only if allowed, with a factual engineering summary. Otherwise use a private patch. Never push to a branch backing a live upstream PR.
2. In Human PR review, give the human [technical notes](templates.md#manual-integration-handoff) in Linear, not a ready-to-post description. The human reviews and understands the change, writes the public text, discloses assistance as required and submits personally. An “Approved” comment cannot dispatch the bot.
3. Verify the human's upstream PR URL, target, author and diff against the reviewed change. Record the link and revision in Linear before entering Maintainer review. Flag discrepancies for review. Do not retry a missing submission.
4. Monitor feedback and record it in Linear. Agents may prepare and test permitted fixes privately. The human handles all upstream communication and publishes every revision, including minor fixes. Repeat both PR reviews for substantial changes. Verify the merge as usual.

The bot submission and autonomous follow-up rules below apply only when the target permits them and manual integration is not required.

## Public staging

Check upstream contribution and AI policies before building. If discussion must precede submission, postpone for human contact. Respect prohibitions. Keep prototypes private until the accountable human moves **Human research review** to **Integration** in Linear. Verify the transition, actor and scope. If identity is ambiguous, stop. This decision permits public preparation in the bot fork only. Avoid upstream mentions, cross-references or notifications during staging.

1. Create or reuse `pixie-scout/<repo>`. Verify its parent, intended upstream base and fork default branch. Keep that branch aligned with upstream. Use a distinct contribution branch and inspect its entire diff and history for unintended files or disclosures.
2. The worker prepares production code and tests in the execution environment. The publisher pushes the checked revision and opens an internal PR as `@pixie-scout`. Explicitly target the **fork's own** base branch. Both branch and internal PR are public. Link them from Linear. Never merge the internal PR.
3. Use the internal PR's actual title and body as the upstream draft from the start. Follow the upstream template. The worker keeps the draft current as the patch evolves. Explain the problem, change, trade-offs, reproduction and tests. Disclose AI involvement and link to [Malkovsky](https://github.com/Malkovsky) as the accountable human. Reserve direct mentions for explicit requests for attention. Keep Scout metadata, scores, private evidence and Linear links off GitHub.
4. In **AI PR review**, an independent reviewer challenges user value, simplicity, maintenance, dependencies, compatibility, tests and portability against the exact diff. Check that the [PR description](templates.md#internal-pr-title-and-description) stands on its own. A maintainer must be able to assess each claim without reading earlier drafts, comments or private records. Discuss objections, responses and evidence in signed Linear comments only. On agreement, the Coordinator summarizes the verdict in Linear and finalizes the draft. An authorized publisher applies any edits to the PR itself. Do not post a separate report on GitHub.

## Submission approval

Read back the internal PR. Bind its exact title and body, PR identity, head SHA, destination repository, base branch and revision and immutable evidence digest to one package ID. Retain the snapshot privately. Record the ID and internal PR link in Linear, then enter **Human PR review**. Keep the ID out of the PR title and description.

On the internal PR, @Malkovsky can post a regular comment such as “Approved” or “Ready for upstream”, or submit a native GitHub **Approve** review. No command, package ID or second Linear approval is required from the human.

Verify the author from GitHub and the original posting or submission time. The decision must follow both the current snapshot and the latest entry into **Human PR review**. A native review must cover the current head. Read the whole message in context: accept only unconditional approval to submit the entire contribution. A quoted approval, an inline acknowledgment of one fix or “Approved once you update the tests” does not qualify. If intent or timing is unclear, hold and ask for clarification.

Record the decision permalink, actor, time and corresponding package ID in Linear. Recheck the original decision and subsequent feedback before acting. A deleted, withdrawn or superseded approval cannot authorize submission. If an edit makes the original decision uncertain, request a fresh comment.

Immediately before submission compare the live branch heads, evidence and internal PR title and body with the approved snapshot. Verify the current Linear state and latest valid human approval. A dismissed, superseded or mismatched approval is invalid. If code, base, evidence or text changes, show the delta and obtain fresh approval after the affected checks. Metadata-only changes do not cancel approval. If unable to guarantee the approved revision, stop.

Open a **new upstream PR** as `@pixie-scout` from the reviewed branch. Copy the approved title and body verbatim. Never regenerate text, append a footer or transfer internal comments at submission. Before any create or retry, check the intended repository, base and head for an existing PR. Reconcile ambiguous results before retrying. Confirm the upstream URL, head SHA, title and body, record both PR links in Linear, then enter **Maintainer review** and close the internal PR without merging.

## Maintainer feedback

Routine integration-only edits may be tested and pushed autonomously to the same PR. For substantial changes, return to Integration and open a new internal PR from a separate revision branch inside the fork: pushing straight to the live head would update upstream immediately. Repeat engineering review and human approval before advancing the existing PR branch to the approved revision. Never create a duplicate upstream PR.

If the measured benefit disappears, pause before pushing, report the comparison and return to Research. If a Pixie feature is needed, ask the human to choose Postponed with a Pixie issue or Dropped as won't fix. Do not promise future support. Record rejection and any revisit condition. Only a verified upstream merge counts as Released.
