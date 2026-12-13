# Fitness rubric

Score the proposed change against the target repository's current behavior. Use one tier per row and add the six values, for a maximum of **85 points**. Score a simpler non-Pixie solution on the same terms. Neither Pixie use nor the parent epic earns points.

| Component | Points | Evidence for the tier |
| --- | ---: | --- |
| Benchmark | 0 / 10 / 25 | **0:** no demonstrated win. **10:** clear measured win against baseline under a stated workload and timed boundary. **25 total:** that win is on an existing target benchmark and there is evidence maintainers value it (for example, a linked maintainer decision citing that benchmark). Existence alone does not establish value. |
| User impact | 0 / 10 / 20 | **0:** no established workload effect. **10:** meaningful end-to-end benefit on an identified user workload. **20:** the change removes a documented limit; link the limit and demonstrate the formerly blocked workload succeeds correctly. A faster inner loop alone establishes no end-to-end points. |
| Ease of adoption | 0 / 10 | **10:** at most 200 changed production lines in the target adoption patch, using the count below. **0:** over 200 or no verified count. |
| Maintenance | 0 / 5 / 10 | **0:** material parallel implementation or migration burden. **5:** manageable added obligation; name what maintainers must own. **10:** removes bespoke code without comparable new burden. An unknown burden earns no verified points. |
| Stars | 0 / 10 | **10:** the target repository has at least 30 stars. Otherwise **0**. |
| Recent activity | 0 / 10 | **10:** at least one commit on the target's default branch has a committer timestamp within the preceding 30 days, including the cutoff. Otherwise **0**. |

Check both repository signals independently at intake and refresh them before pickup. Record the UTC observation time, star count and latest default-branch commit link and date. Use the same snapshot for worker and reviewer comparisons. Missing data earns zero for that signal; mark it unknown. Neither threshold is required for eligibility.

For ease, compare the exact candidate against the pinned target baseline. Count production additions **plus** deletions, not net growth. Replacing one line counts as two; a pure rename counts as zero. Include required build/configuration and generated production changes; exclude tests and benchmarks. Record the base, candidate, counted paths, exclusions and totals. A patch with 120 additions and 80 deletions qualifies; one more production deletion takes it over the threshold.

Keep separate **expected** and **verified** component scores and totals on the issue. Expected points are a forecast: state assumptions and the test that could disprove them. For verified points, link measurements, workload evidence and patch counts. Mark missing evidence **unknown** and count it as zero in the verified total; keep that distinct from evidence showing no benefit. Name material regressions separately with their workload, magnitude if known, and consequence. Do not silently subtract points or hide a regression behind the total.

For example, a clear win on a new microbenchmark, no end-to-end measurement, 180 changed production lines and a manageable dependency earn 25 points. With 29 stars and a commit yesterday, the verified score is **10 + 0 + 10 + 5 + 0 + 10 = 35/85**. Record user impact as unknown. If end-to-end benefit is expected, its 10 forecast points belong only in the expected total. Use the score to inform the next investigation budget under [the workflow](workflow.md); it is neither permission to publish nor a substitute for review.
