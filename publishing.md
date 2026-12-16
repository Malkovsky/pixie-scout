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

Only an [enrolled publisher](operations.md#publishing-enrollment) performs GitHub writes. Keep the bot credential inaccessible to ordinary agents, child sessions and builds. Never put it in a profile, global environment, prompt, log or issue. Never run target code, tests or repository hooks as the publisher. Pass immutable artifacts between the worker and publisher. Recheck the bot identity and scope before writes. Stop if anything resolves to a personal account. The handbook specifies checks; it does not enforce OS permissions.

## Public staging

Check upstream contribution and AI policies before building. If discussion must precede submission, postpone for human contact. Respect prohibitions. Keep prototypes private until the accountable human moves **Human research review** to **Integration** in Linear. Verify the transition, actor and scope. If identity is ambiguous, stop. This decision permits public preparation in the bot fork only. Avoid upstream mentions, cross-references or notifications during staging.

1. Create or reuse `pixie-scout/<repo>`. Verify its parent, intended upstream base and fork default branch. Keep that branch aligned with upstream. Use a distinct contribution branch and inspect its entire diff and history for unintended files or disclosures.
2. The worker prepares production code and tests in the execution environment. The publisher pushes the checked revision and opens an internal PR as `@pixie-scout`. Explicitly target the **fork's own** base branch. Both branch and internal PR are public. Link them from Linear. Never merge the internal PR.
3. In **AI PR review**, an independent reviewer challenges user value, simplicity, maintenance, dependencies, compatibility, tests and portability against the exact diff. Record the assessment through a signed bot comment. Resolve material objections before advancing. A bot comment cannot count as a human review.
4. On agreement, the Coordinator posts the proposed upstream title and full body as a designated internal PR comment via the publisher. Follow the upstream template. Explain the problem, change, trade-offs, reproduction and tests. Disclose AI involvement and identify `@Malkovsky` as accountable. Keep Scout metadata outside the proposed text. Never expose private evidence, workspace links or credentials on either PR.

## Submission approval

Bind the destination repository, base branch and revision, internal PR, head SHA, immutable evidence digest and exact proposed title and body to one immutable package ID. Retain the snapshot privately. Show the ID alongside the proposed text and link the comment from Linear. Enter **Human PR review**.

`@Malkovsky` checks the diff and maintainer-facing text, then submits a native GitHub **Approve** review on that internal PR with the package ID in the review body. GitHub associates the review with code, not the editable description. Record the review URL, actor, commit and ID in Linear. No second Linear approval is needed.

Immediately before submission verify the current Linear state, latest valid human approval, exact snapshot, live branch heads and comment contents. A dismissed, superseded or mismatched approval is invalid. If code, base, evidence or text changes, show the delta and obtain fresh approval after the affected checks. Metadata-only changes do not cancel approval. If unable to guarantee the approved revision, stop.

Open a **new upstream PR** as `@pixie-scout` from the reviewed branch using only the approved title and body. Never transfer internal comments. Before any create or retry, check the intended repository, base and head for an existing PR. Reconcile ambiguous results before retrying. Confirm the upstream URL and revision, record both PR links in Linear, then enter **Maintainer review** and close the internal PR without merging.

## Maintainer feedback

Routine integration-only edits may be tested and pushed autonomously to the same PR. For substantial changes, return to Integration and open a new internal PR from a separate revision branch inside the fork: pushing straight to the live head would update upstream immediately. Repeat engineering review and human approval before advancing the existing PR branch to the approved revision. Never create a duplicate upstream PR.

If the measured benefit disappears, pause before pushing, report the comparison and return to Research. If a Pixie feature is needed, ask the human to choose Postponed with a Pixie issue or Dropped as won't fix. Do not promise future support. Record rejection and any revisit condition. Only a verified upstream merge counts as Released.
