# Lauren Tan (@poteto) and independent evidence for verification

Read on 2026-12-20 against [Tan’s post of 2026-12-07](https://x.com/poteto/status/2130046873268334977) and [Base Harness 2.1.0](../../../../CHANGELOG.md) at `c5ce828`. The studies below report their own experiments. We reviewed their methods and results without replicating them.

## 1. Does a narrowly scoped check improve reliability and reduce tokens?

### Takeaway

A startup probe helped agents ship web apps that launched. The result depended on which failures the probe could observe.

### Cited Findings

- [Mehta, 2026-09-29, sections IV and VII](https://arxiv.org/pdf/2608.28795v2#page=13) varied available verification tools across six models. Startup survival rose from 166/192 builds with no verification tools to 191/192 with a boot probe. Shell access yielded 190/192.
- [Section IV-C](https://arxiv.org/pdf/2608.28795v2#page=15) reports median token use per run of 262k without verification, 214k with the probe and 615k with shell access. A server could still start and then fail on its first API request.

### Inferences

- **Inference.** Start with the cheapest check that exercises the failure. For coupon allocation, observe the result per line and total against an independent expected result. A build alone leaves the entire pricing claim open.

### Gaps

- Repeated runs within the same model were correlated. This web app study gives no estimate of savings on C# tickets. Measure full-run usage locally, including tool results and retries.

## 2. Should Harness minimize every instruction and skill?

### Takeaway

The evidence favors measuring individual contributions. Always-loaded repository context, curated specialist procedures and public software skills serve different tasks.

### Cited Findings

- [Gloaguen et al., 2026-09-29, section 4.2](https://arxiv.org/html/2602.11988v3) reported that generated context files increased mean inference cost by 20% on SWE-bench Lite and 23% on CTXbench. Neither change in resolution rate was statistically significant. Developer-written files performed better than generated files on CTXbench. Their advantage over no file was inconclusive.
- [Li et al., SkillsBench, 2026-06-14](https://arxiv.org/html/2602.12670v4) paired 87 tasks across eight domains with curated skills. Across 18 model and harness configurations, average task pass rate rose from 33.9% to 50.5%, a gain of 16.6 percentage points.
- [Han et al., SWE-Skills-Bench, 2026-10-27](https://arxiv.org/html/2603.15401v2) measured the fraction of executable checks passed on requirements derived from public software skills. The mean moved from 76.6% to 76.9%. With ten requirements per skill, the authors detected no significant effect for 92 of 98 skills.

### Inferences

- **Inference.** Keep mandatory authority rules. Evaluate one optional procedure at a time using the same task, model, host and checks. Retain instructions that supply missing knowledge or improve the observed result.

### Gaps

- A fraction of checks passed and a fraction of tasks solved have different denominators. Inference cost also depends on pricing. Neither metric can establish local token savings. The studies leave the value of each Harness skill open.

## 3. Which low-cost comparison could disprove the proposal?

### Takeaway

The previous coupon trial reached its score ceiling on first drafts. A blinded review of known patches can expose false confidence with a smaller workload.

### Cited Findings

- As reviewed on 2026-12-20, the [YGZ comparison](../../../formal-methods-skills-research/research_notes/ygz-agent-comparison/README.md) records six drafts passing all 2,354 cases. A deliberately faulty patch failed 602. The study recorded elapsed time but lacked token counts.
- The [existing observer](../../../formal-methods-skills-research/research_notes/ygz-agent-comparison/ticket.md) returns real C# results. [Replay scoring](../../../../.agents/skills/improve-harness/references/replay-scoring.md) accepts reviewer observations and preserves incomplete runs.

### Inferences

- **Proposal.** Review the faulty patch and a known passing patch separately in shuffled, isolated copies. Hide labels and scoring files. Give both arms the same prompt, revision, host, model, tools, authority and time limit. Only the candidate arm gets a short instruction to compare an observed cart with an independently calculated expected allocation.
- **Decision.** Require a reproducible failing input with expected and observed values on the faulty patch. Reject false alarms on the passing patch. Score both arms independently against the same hidden evidence. Continue only if the candidate gains a correct verdict without losing one, or ties on correct verdicts with lower measured token use. Treat missing measurements as unknown. Preserve timeouts.

### Gaps

- This proposed screening exercise measures the instruction’s added value. A tie at ceiling leaves quality gains unresolved. Repeat on unseen defects before changing defaults. No replay ran for this note.
