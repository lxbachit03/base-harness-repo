# mock-sources

Local clones of real repositories, used as source code for experiments and skill
replays (for example `matt-diagnosing-bugs` or `blast-radius` on a real codebase).
Only this README is tracked; every clone here is ignored by Git.

| Folder | Source | Cloned |
| :--- | :--- | :--- |
| `YGZ-Microservices-Multitenancy/` | https://github.com/lxbachit03/YGZ-Microservices-Multitenancy | 2026-12-05, `main` at `b144931` |
| `YGZ-harness-replay/` | the YGZ clone above, plus the Harness as a consumer repository receives it (`AGENTS.md`, `docs-harness/`, `.claude/`, `.agents/` from base `1756136`) | 2026-12-06, branch `harness-replay` at `b144931`; for end-to-end replays such as `matt-retro` ([#126](../harness-improvements/1206-add-wayfinder-and-retro-skills.md)) |
| `gold-landing/` | our own DemoGold page, copied from `D:/repos/gold-landing`; not a clone, no Git history ([study](<../R&D/gold-landing-clone-research/reports/Cloning a chess-themed landing page with self-made 3D art works without a build step.md>)) | 2026-12-25, trophy added the same day |
| `trader-trophy/` | our own 3D trophy for the DemoGold page, copied from `D:/repos/trader-trophy`, plus its build scripts; not a clone, no Git history ([study](<../R&D/gold-landing-clone-research/reports/Cloning a chess-themed landing page with self-made 3D art works without a build step.md>)) | 2026-12-25 |

Reset a clone to its pinned commit after an experiment that changed it, and push
nothing from here.
