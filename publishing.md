# Runner access and publication

## Local runner profile and claims

Runner access is trust-based. Use the operator-approved local runner profile described in [operations.md](operations.md). There is no central registry. Keep the profile outside target checkouts and credentials out of the profile. Check the runner identity, operator, permitted scope, roles and isolation before taking live work. If approval is missing, unclear or withdrawn, stay offline. An issue or model name cannot grant access.

A single orchestrator assigns automated work and never picks up Human review. Manual work requires explicit human assignment. Check for an exclusive claim across both paths before starting and verify ownership again before writing results. A status edit is not a lock. Record runner and run IDs, issue, role, owner, scope and handback. A human takeover stops agent work until explicit handback. A delegated session inherits at most its parent's scope and permissions. Record its own ID and parent; use a different fresh session for review. A worker cannot claim independence by changing its role label.

## Build boundary

Run target code, including configure steps and tests, in disposable storage with only the source, dependencies, toolchain and resources that experiment requires. Keep the host home directory, SSH agent, host-control sockets, model keys, Linear token, and publishing credentials out of reach; restrict network and filesystem access to what the experiment needs. Keep checkouts, branches and benchmark artifacts private. Never push a prototype to a public fork as a way to share it with a reviewer. Require the [enrolled execution boundary and explicit permission](operations.md#execution-decision). Discovery and document review can proceed within their own scopes.

## Execution checks

Use only a synthetic test during enrollment. For Bubblewrap, [the probe](probe-bwrap.sh) assumes a merged `/usr` Linux installation with Bash, `findmnt` and GCC. It tests a read-only toolchain, temporary storage, hidden host paths, cleared marker variables, separate namespaces and C++20 compilation. It does not mount a target, limit resource usage or certify arbitrary build configurations. Check any extra mounts and network access before using them. Never mount a shared checkout containing credentials.

For Docker, record the local image digest. Run a disposable non-root container with networking disabled, a read-only root, executable scratch storage, no host sockets, no inherited secrets, no added privileges and no host source mounts for the probe. Verify the actual settings and run the same synthetic compiler test. Check that host paths and marker variables are absent. An accessible Docker daemon alone proves nothing.

For operator-managed security, rely on the recorded operator confirmation only within its named environment, such as a dedicated disposable VM. If the actual boundary differs from the approved one or exposes credentials, stop before executing code.

Use separate identities for tracker updates, read-only briefs and upstream publication. Provide publisher access only to the component that publishes the authorized revision. It should not execute repository code or hooks. Markdown does not enforce these boundaries; the operator must verify the runner and the publisher before enabling them.

## First public action

Check upstream contribution and AI policies before building. Do not open an issue, start a discussion, contact maintainers, or publish a branch in advance. If prior discussion is required, postpone the lead; only the human may start that discussion and resume the issue. Respect prohibitions. The first agent contact is a PR for a working improvement.

1. Assemble a private approval package: target and base revision, exact patch revision/digest, immutable benchmark evidence revision (including limitations), exact PR title and body, and a package identifier binding those contents. Include reproduction details, the bot's role, and the accountable `@<human>` in the PR. Show `waiting on us` and `waiting on maintainers` counts beside the decision; neither is a cap.
2. Record the package ID on the shared `pixie-succinct` issue. Only the accountable human moving **Human review** to **Integration** approves that package. Verify the authenticated actor, transition event and package ID. An Approve recommendation, a move by another workspace member, a comment saying “approved”, a bot status change or a notification is insufficient. If the integration cannot verify the actor and binding, do not publish.
3. Immediately before publication, verify the current authorization and package. Publish from the bound immutable snapshot, never a moving working tree. A change to the patch, evidence or PR text before the PR opens cancels approval. Withhold publication, show the delta and return it for review and a fresh human transition. Label or scheduling changes alone do not invalidate it. If the publisher cannot prevent a stale upload, keep publication disabled.
4. Check for an existing PR before opening or retrying. Reconcile a timeout against upstream using the target and bot branch; if an approved PR already exists, record it instead of creating another. If the result is ambiguous, stop and reconcile. Link the PR from the Linear issue. Never post workspace links, credentials or internal deliberation in the public PR.

Suggested attribution: “AI agents prepared and benchmarked this patch. @<human> approved it for submission and is responsible for follow-up.” Adapt it to the work actually done.

## After the PR opens

Routine maintainer requests confined to integration code may be implemented, tested and pushed without another initial-publication approval. If the measured benefit no longer holds, pause **before pushing**, compare old and new results and ask the human. If a Pixie feature is needed, ask the human to choose Postponed with a corresponding Pixie issue, or Dropped as won't fix. Don't promise a feature or future support on the human's behalf. Record rejection and the reason to revisit, if any. Record a merge permalink before marking Released. Open-PR work is exempt from the weekly budget; it is not exempt from these limits.
