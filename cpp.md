# C++ skill guide

Scout uses [ai_for_cpp](https://github.com/Malkovsky/ai_for_cpp/tree/7f2452e059bd2326f0893b5ee385a192731683c1/skills) as an optional engineering reference. The orchestrator passes the relevant skill names and source to the assigned agent. Only that agent reads the selected `skills/<name>/SKILL.md` files and applicable dependencies. Discovery and scheduling need no benchmark instructions.

## Read the pinned source

Use the approved checkout from the runner profile. For example, from that checkout:

```sh
git show 7f2452e059bd2326f0893b5ee385a192731683c1:skills/optimization-experiment/SKILL.md
```

Read from the commit even when the working tree has edits. If the profile permits online access instead, follow the pinned link above. Never substitute a moving branch or a similarly named skill from the target. If unavailable, use the target's own instructions and note the gap. No checkout, plugin or MCP installation is required.

## Choose by task

| Assignment | Read when applicable |
|---|---|
| Plan a C++ optimization | `optimization-experiment` for the baseline, equivalent variants, correctness checks and stop criteria. |
| Check regressions | `benchmarks-affected` to identify other operations that exercise the changed code. |
| Measure with Google Benchmark | `benchmarks` for sampling and interpretation. Add `benchmarks-compare-revisions` for committed revisions in separate builds. |
| Build or diagnose | `cmake` for CMake projects, `diagnose-segfault` for a native crash. |
| Audit the result | Independently select the applicable methods above. Challenge the benchmark's relevance and what the timed region excludes. |
| Preserve a reusable finding | `capture-learnings` for the reasoning. Record the scoped finding and evidence on the existing Linear issue, not in the upstream project. |

Use the target's build system, tests and benchmark harness. Do not introduce a dependency or change upstream conventions for a skill. Scout's isolation, budget, blind review and publication rules still apply. Reading guidance never authorizes script execution, external uploads or committing a prototype.

## Evidence to retain

Even without the reference, compare equivalent inputs, compiler flags, CPU targets and measurement boundaries. Check correctness first. Report construction cost separately from steady-state queries when relevant. If the proposed benefit is peak memory, measure the full lifetime that determines the peak. State what could not be measured.

For example, if a custom reader benchmark starts after building the index, use it for query latency. A smaller serialized index alone cannot establish lower peak memory during loading. Ask for a separate measurement before crediting that claim.
