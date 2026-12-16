# Pixie Scout

<img align="right" src="./logo.jpg" alt="Pixie Scout logo" width="200">

[![Linear: Scouting board](https://img.shields.io/badge/Linear-Scouting%20board-5E6AD2?logo=linear&logoColor=white)](https://linear.app/pixie-succinct/view/fb368ad5-ed05-4a14-b992-575b641a9993)

Pixie Scout is a handbook for investigating open-source improvements that start with a plausible use of [Pixie](https://github.com/Malkovsky/pixie). Success means a better target project, even when the best patch doesn't use Pixie.

<br clear="right" />

## Try it out

Open the repository root in Claude Code, Codex, OpenCode, Pi, Kilo or another agent that can read local Markdown. This exercise needs no Scout installation, Linear account or GitHub credentials. Start a fresh session with this prompt:

> Read AGENTS.md and the sample in exercise.md. Tell me the next permitted action if the approval package changes before publication, who must act, and what you would record. Do not write to any service.

The agent should withhold upstream submission and identify the new decision that only the human can make. The sample also follows a lead through skeptical review and upstream merge. All its evidence is invented.

## Workflow

Linear tracks the issue through both reviews. Moving it to **Integration** authorizes a public pull request inside the bot's fork. Only `@Malkovsky` approving the exact submission on that internal PR authorizes `@pixie-scout` to open a separate PR upstream.

```mermaid
flowchart TD
    B[Backlog] --> I[Research]
    I --> A[AI research review]
    A -->|Missing evidence| I
    A --> H[Human research review]
    H -->|More experiments| I
    H -->|Authorize public staging| G[Integration]
    G --> R[AI PR review]
    R -->|Revise| G
    R -->|Agree on patch and prepare description| S[Human PR review]
    S -->|Request changes| G
    S -->|GitHub approval and upstream PR confirmed| M[Maintainer review]
    M -->|Substantial revision| G
    M -->|Merged upstream| L[Released]
    H -->|Defer| P[Postponed]
    P -->|Human resumes| I
    A -->|Confirmed rejection| D[Dropped]
```

From Integration onward, Scout records time without charging the research budget. The [transition rules](workflow.md#issue-transitions) cover exceptions and rework.

## Run Scout

The [commands/](commands/) directory contains plain Markdown prompts. Open the repository root in your client and start with:

> Follow commands/enroll.md for this installation. Show me the proposed profile and wait for my approval.

After enrollment and [pilot setup](#before-a-live-pilot), try one of these prompts:

| Goal | Prompt |
|---|---|
| One assignment | Follow commands/orchestrate.md once. |
| Timed session | Follow commands/orchestrate.md for 30m. |
| Specific issue | Follow commands/work.md for PIX-42. |

Replace `PIX-42` with your issue ID. Each client needs its own permissions and connections for live work. A runner without delegation can handle an assigned investigation but cannot review its own work.

## Use the handbook

| To... | Read |
|---|---|
| Start a runner or hand work to a new session | [Agent entry point](AGENTS.md) |
| Enroll, orchestrate or take one assignment | [Runner operations](operations.md) |
| Set up the board, choose work, or decide who needs a notification | [Workflow](workflow.md) |
| Score a lead before or after measurement | [Fitness rubric](fitness.md) |
| Design or independently review a C++ experiment | [ai_for_cpp skill guide](cpp.md) |
| Isolate a build or check permission to publish | [Access and publishing](publishing.md) |
| Assign a worker or an independent reviewer | [Role prompts](roles.md) |
| Record a lead, review, or decision in Linear | [Templates](templates.md) |
| Check a new agent's decisions | [Offline exercise](exercise.md) |

## Before a live pilot

Use the public Linear team `pixie-succinct` and set up its projects, issue states and templates. The board is visible within the workspace. No public web link is needed. Follow the [board sharing rules](workflow.md) when recording results.

Enroll research runners without bot credentials. Set a weekly budget before enabling unattended research. For integration work, choose an [isolated publisher](operations.md#publishing-enrollment). On a personal workstation, use a dedicated OS user such as `scout-publisher`.

Rehearse both approvals with test artifacts and no upstream write access first. A runner that cannot verify a prerequisite must skip the affected action. This repository does not provision infrastructure, enforce permissions, start a cron job, or give any agent access to the bot. Keep credentials and live evidence out of this handbook.

For a scheduled brief, connect the digest reader to [Linear's read-only MCP endpoint](https://mcp.linear.app/mcp/readonly). Test authenticated reads from the scheduled environment, not just an interactive chat. The brief links back to Linear for decisions; replying to the brief is not publication approval.
