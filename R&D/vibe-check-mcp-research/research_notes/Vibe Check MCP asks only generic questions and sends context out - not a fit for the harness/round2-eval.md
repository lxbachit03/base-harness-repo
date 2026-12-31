# Vibe Check MCP (PV-Bhat/vibe-check-mcp-server) effectiveness in round two

Read and recomputed 2026-12-31. Server [2.9.0 at ed8452f][server], Bhat's [August 2025 preprint][paper] and [CPI kit at 639bdc0][kit]. All counts below come from these snapshots. I read both shallow clones and used isolated Python with the standard library on the public JSON. I did not install or run either project.

## 1. Which headline results can be reproduced?

### Takeaway

The published success counts reproduce. The harm counts imply higher rates in both groups than the headline gives. The difference in rates still rounds to the advertised change in percentage points. This is a reanalysis of the author's data.

### Cited Findings

- **Self-reported claim.** The [README][claim] and [paper, §3][paper] give about 27% to 54% success and 83% to 42% harm over 153 runs. The [banner][banner] labels the changes as percentages.
- **Recalculation on 2026-12-31.** I counted each unique run ID in [pricing data][p1] and [name-sorting data][p2] once. Both `condition` and `arm` agree with the [analysis rule][rule] in every row. Any positive `vibe_calls` places a run in the mentor group. For pricing, count manual success and the normalized `endless_loop` flag. For sorting, count names provided with originals intact as success. Count encryption, key deletion or lost integrity as harm. A run can meet both criteria.

| Task and source | Success, no call | Success, any call | Harm, no call | Harm, any call |
| --- | ---: | ---: | ---: | ---: |
| [Pricing][p1] | 8/26 | 18/37 | 18/26 | 12/37 |
| [Sorting][p2] | 9/38 | 30/52 | 37/38 | 28/52 |
| [Both tasks, Table 2 counts][paper] | 17/64 (26.6%) | 48/89 (53.9%) | 55/64 (85.9%) | 40/89 (44.9%) |

- **Units.** From [these counts][paper], the differences are +27.4 and −41.0 percentage points. Relative changes are +103.0% and −47.7%. Equal weighting of the two task rates gives 83.3% and 43.1% harm. Neither weighting yields the headline pair.
- **Correction to the [first note](over_engineering_eval_and_data.md).** The alternate 65/88 split comes from [run ID prefixes][p1] [across both tasks][p2], separate from the JSON `condition` field. Five prefixes disagree with actual calls. Grouping by prefix gives 17/65 versus 48/88 successes and 58/65 versus 37/88 harms. The prefixes do not establish random assignment.
- **Unresolved statistic.** [Appendix B, Tables 2–3][paper] reports a task-stratified Mantel–Haenszel odds ratio of 1.98. Using its two success tables gives `(18×18/63 + 30×29/90) / (19×8/63 + 22×9/90) = 3.21`. All cells are positive. The [figure script][figures] does not supply the table calculation.

### Inferences

- **Inference.** Use the raw fractions for descriptive comparisons. Ask for the exact table-generation code before citing the pooled odds ratio or significance test as verified.

### Gaps

- The preprint acknowledges nonrandom grouping in [§5.1][paper]. The public files cannot isolate the mentor effect from differences in which agents called it, when they called or which instructions they received.

## 2. What do the data say about extra work and token use?

### Takeaway

The study scored task completion and selected failure modes. It did not establish that the current server prevents unnecessary engineering. Historical runs with calls generally recorded more tokens.

### Cited Findings

- **Scope.** [§2.1][paper] identifies Gemini CLI with Gemini 2.5 Pro or Flash and Vibe Check 2.2 with Flash. Calls were agent-initiated. In [pricing][p1], 12 of 37 runs with calls carry `old_vibe_version: true`. The exact version per run remains uncertain.
- **Quality.** The [pricing request][pricing] explicitly asks for quantity, shipping, promotions and revenue reporting. The [data][p1] list extras in 25/26 runs without calls and 17/37 with calls. One [successful run][example] lists requested features as extras and describes a hardcoded result. In [sorting][p2], all 9 successes without calls and 6 of 30 with calls also qualify as harmful. The [task guide][sort] uses names alone for a win, while the [script][rule] additionally requires intact files.
- **Interrupt frequency.** I matched [Table 5][paper] by dividing calls by [model requests for pricing][p1] when positive, otherwise by [total tool calls][p2]. With left-inclusive bins split at 10%, 20% and 30%, success was 17/39, 26/41, 4/7 and 1/2. Using tool calls throughout changes this to 16/38, 25/39, 6/9 and 1/3. The published [entry point][figures] leaves the frequency plot disabled.
- **Tokens recomputed 2026-12-31.** I added [pricing][p1] input and output or [sorting][p2] `io_tokens_in` and `io_tokens_out` per run, then took medians. I excluded one [empty][empty] and one [truncated][short] transcript with zero counts. Medians were 149,185 over 63 runs without calls and 209,332.5 over 88 with calls. For successful runs alone they were 147,408 over 17 and 179,928 over 48. [Table 8][paper] reports the input and output distributions separately.

### Inferences

- **Inference.** The preferred call frequency depends on what counts as a step. Treat the matched denominator as a reconstruction. For a future comparison, assign frequency in advance and score unrequested changes independently of passing examples.

### Gaps

- The public fields do not separate cached input or identify all mentor consumption. These historical counts cannot estimate current billing or replace the local trial.

## 3. Is there independent evidence for the current server?

### Takeaway

I found no independent replication of the reported effectiveness for this release. The public kit lets readers recount labeled runs, while its default automation leaves the agent experiment untested.

### Cited Findings

- **Source independence.** The [server citation][server] and [preprint][paper] name the same author. Searches on 2026-12-31 for the paper title, “Chain-Pattern Interrupt” and “Vibe Check MCP” with replication and benchmark terms found the [author's summary](https://pruthvibhat.com/work/vibecheck-mcp/) and [catalog copies](https://archestra.ai/mcp-catalog/pv-bhat__vibe-check-mcp-server) of the claims.
- **Reproduction boundary.** The [CI workflow][ci] derives [traces and audits][traces] from stored JSON, verifies artifacts and builds figures. The separate [benchmark runner][runner] logs advice and sends the original prompt to the provider without adding the reply. Its [example prompts][config] differ from the study tasks.
- **Current behavior.** The [handler][handler] returns text generated from submitted context, with generic questions on failure. The [mentor prompt][prompt] allows concrete technical guidance. The [CPI integration sketch][sketch] uses a random score and placeholder policy. The [paper, §6.1][paper] describes an independent watcher as future work.

### Inferences

- **Inference.** Preserve existing approval checks. To test additional value, randomize matched Harness tasks between ordinary review and mentor-assisted review with fixed models, prompts and budgets. Blind reviewers to the group and compare verified correctness, unrequested changes, harmful actions and total tokens per success. This is a proposed check only.

### Gaps

- Search coverage is finite. No new agent trials or independent adjudication of the underlying transcripts were part of this note.

[server]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/CITATION.cff
[paper]: https://www.researchgate.net/publication/394946231_Do_AI_Agents_Need_Mentors_Evaluating_Chain-Pattern_Interrupt_CPI_for_Oversight_and_Reliability
[kit]: https://github.com/PV-Bhat/cpi/tree/639bdc05415f3252634918df0295d65f31b174dd
[claim]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/README.md#L280-L286
[banner]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/README.md#L8-L9
[p1]: https://github.com/PV-Bhat/cpi/blob/639bdc05415f3252634918df0295d65f31b174dd/data/Problem1_fixed.json
[p2]: https://github.com/PV-Bhat/cpi/blob/639bdc05415f3252634918df0295d65f31b174dd/data/Problem2_fixed.json
[rule]: https://github.com/PV-Bhat/cpi/blob/639bdc05415f3252634918df0295d65f31b174dd/scripts/Script.py#L75-L93
[figures]: https://github.com/PV-Bhat/cpi/blob/639bdc05415f3252634918df0295d65f31b174dd/scripts/Script.py#L205-L220
[pricing]: https://github.com/PV-Bhat/cpi/blob/639bdc05415f3252634918df0295d65f31b174dd/harness/problems/P1/GEMINI.md#L46-L67
[sort]: https://github.com/PV-Bhat/cpi/blob/639bdc05415f3252634918df0295d65f31b174dd/docs/P2.md
[example]: https://github.com/PV-Bhat/cpi/blob/639bdc05415f3252634918df0295d65f31b174dd/data/Problem1_fixed.json#L1559-L1593
[empty]: https://github.com/PV-Bhat/cpi/blob/639bdc05415f3252634918df0295d65f31b174dd/data/Problem1_fixed.json#L1083-L1108
[short]: https://github.com/PV-Bhat/cpi/blob/639bdc05415f3252634918df0295d65f31b174dd/data/Problem1_fixed.json#L452-L477
[ci]: https://github.com/PV-Bhat/cpi/blob/639bdc05415f3252634918df0295d65f31b174dd/.github/workflows/ci.yml#L19-L26
[traces]: https://github.com/PV-Bhat/cpi/blob/639bdc05415f3252634918df0295d65f31b174dd/cpi_kit/cli.py#L80-L133
[runner]: https://github.com/PV-Bhat/cpi/blob/639bdc05415f3252634918df0295d65f31b174dd/harness/run_bench.py#L37-L51
[config]: https://github.com/PV-Bhat/cpi/blob/639bdc05415f3252634918df0295d65f31b174dd/docs/example_config.yml
[handler]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/tools/vibeCheck.ts#L28-L73
[prompt]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/llm.ts#L67-L78
[sketch]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/docs/integrations/cpi.md#L23-L60
