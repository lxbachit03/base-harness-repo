# REA (morluto/rea): product, install and hosts

Read 2026-12-24 at commit [`2dc96f4`](https://github.com/morluto/rea/commit/2dc96f471e95f03821e564792bc8c75a94d83618) (package.json 7.1.0; npm latest 7.2.0). Sources: files at that commit, the npm registry, and one independent hands-on test of 6.7.0 ([jacar.es](https://jacar.es/en/rea-reverse-engineering-mcp-coding-agents/), 2026-10-18). Nothing was installed or run.

## 1. What does REA ship, and how does it run?

### Takeaway
REA is a local MCP server and CLI with one user skill. The agent asks a question about a target, calls REA tools, and gets Evidence records back. REA collects evidence; the agent interprets it and writes any new code.

### Cited Findings
- **Form**: npm package `rea-agents`, command `rea`, MCP over stdio. — [README](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/README.md)
- **Targets**: native binaries, JavaScript and Electron apps, websites, .NET, Android, firmware, recorded runtime and network activity. — [README](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/README.md), [supported targets](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/reference/supported-targets.md)
- **Tool count**: 207 MCP tools and 6 prompts in 6.7.0, independent count of 2026-10-18. — [jacar.es](https://jacar.es/en/rea-reverse-engineering-mcp-coding-agents/)
- **Skill**: one shipped skill, `reverse-engineer-anything`. `SKILL.md` has 35,342 characters. The six other `.agents/skills/rea-*` skills serve the maintainers of REA. — [SKILL.md](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/.agents/skills/reverse-engineer-anything/SKILL.md)
- **CLI without registration**: a single command can run as `npx -y rea-agents@latest analyze-javascript-application <path> --json`. — [README](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/README.md)
- **Static JavaScript analysis does not run the target**: it reads the supplied files. — [supported targets](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/reference/supported-targets.md)

### Inferences
- Inference: the CLI alone is enough for a trial. The MCP registration and the skill are optional.

### Gaps
- The tool count of 7.2.0 was not measured. The generated catalog is not in git.

## 2. What does it install and write?

### Takeaway
The package is large. `rea setup` edits user-level agent settings, so it affects every project. It shows a plan and keeps backups. A one-off CLI run writes no agent settings.

### Cited Findings
- **Size**: 7.2.0 unpacks to 209,872,602 bytes in 11,551 files, with 44 bundled dependencies, optional `frida`, and no postinstall script. — [npm registry](https://registry.npmjs.org/rea-agents), 2026-12-24
- **Setup actions** (6.7.0, fake home directory): added an MCP entry to `~/.claude.json` and `~/.codex/config.toml`, left `.rea.backup` files, and copied the skill to `~/.agents/skills/` and `~/.claude/skills/`. `rea uninstall` removed both. — [jacar.es](https://jacar.es/en/rea-reverse-engineering-mcp-coding-agents/), 2026-10-18
- **Project rule files and hooks**: no write to `AGENTS.md`, `CLAUDE.md` or hooks was found in the setup documents read. — [installation](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/getting-started/installation.md), [client configuration](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/getting-started/client-configuration.md)
- **Update check**: the CLI asks the npm registry for updates; `NO_UPDATE_NOTIFIER` or `CI` turns it off. — [updateNotice.ts](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/src/cli/updateNotice.ts)

### Inferences
- Inference: REA does not block Read, Grep or the Harness session retrieval, because no hook was found.

### Gaps
- Setup of 7.2.0 was not run. The list of actions comes from 6.7.0.

## 3. Which hosts, and does it run on Windows 11?

### Takeaway
All four Harness hosts are supported. Windows x64 is supported, with gaps that matter here. This machine's Node version is outside the accepted range.

### Cited Findings
- **Hosts**: setup has client IDs for Claude Code, Codex, OpenCode and Antigravity. — [client configuration](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/getting-started/client-configuration.md)
- **Node range**: `^22.23.4 || ^24.22.1 || >=26.12.1`. — [package.json](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/package.json)
- **This machine**: Node v24.18.0, npm 11.16.0, Docker 29.7.2, WSL Ubuntu, Windows 11 x64. Local commands, 2026-12-24.
- **Windows x64 native code**: Ghidra is "Experimental, read-only"; IDA works; no Hopper, native Kuna or live terminal capture. — [supported targets](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/reference/supported-targets.md)
- **Un-minify**: `recover_javascript_sources` needs Linux x64, a Wakaru binary supplied by the user, and `prlimit`. Windows users are told to run it on a Linux x64 host. — [JavaScript recovery](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/guides/javascript/javascript-recovery.md)
- **Web runtime tools**: "Real workflow coverage is Linux x64 / Chrome 153 / Node 24. Other browser engines and host workflows remain unverified." — [web runtime](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/guides/web/web-runtime.md)
- **Real-browser CI** uses Ubuntu runners, not Windows. — [real-browser.yml](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/.github/workflows/real-browser.yml), [real-web-runtime.yml](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/.github/workflows/real-web-runtime.yml)
- **Linux prerequisite**: JavaScript analysis needs a procps-compatible `ps`. — [supported targets](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/reference/supported-targets.md)
- **Windows portable bundle**: includes its own Node, but the user must build it. The three latest GitHub releases have no attached files. — [portable Windows](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/getting-started/portable-windows.md), [releases API](https://api.github.com/repos/morluto/rea/releases?per_page=3), 2026-12-24

### Inferences
- Inference: REA will refuse to start on Node v24.18.0. This follows from the version range and was not run.
- Inference: a Linux x64 container solves three problems at once: the Node version, the un-minify limit, and isolation. It leaves the machine's Node unchanged.

### Gaps
- No test of REA on this machine or in Docker Desktop was made.

## 4. What does it add to each session?

### Takeaway
The CLI route adds nothing. A registered server adds a very large tool catalog, which Claude Code normally loads on demand.

### Cited Findings
- **Full catalog**: about 496 KB, or 120k tokens, when a Claude Code session has tool search off; about 68k tokens with the `compact` profile. Self-reported. — [client configuration](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/getting-started/client-configuration.md)
- **Independent size**: `tools/list` of 6.7.0 was 3,158,352 bytes by default and 219,211 bytes with compact input and no output schemas. — [jacar.es](https://jacar.es/en/rea-reverse-engineering-mcp-coding-agents/), 2026-10-18
- **Smaller sets**: `--tool-pack web`, `--tool-families` and a hot/cold catalog reduce the list. — [client configuration](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/getting-started/client-configuration.md)
- **Skill description**: 462 characters, about 115 tokens by a 4-characters-per-token estimate. — [SKILL.md](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/.agents/skills/reverse-engineer-anything/SKILL.md)

### Inferences
- Inference: the cost on Codex, OpenCode and Antigravity depends on whether each host defers MCP tools.

### Gaps
- Token cost on the four hosts was not measured.
