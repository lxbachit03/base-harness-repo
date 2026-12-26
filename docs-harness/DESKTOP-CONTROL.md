# Desktop and browser control

Read this file when a task drives a web page or a Windows app through its UI. It
says which tool each host uses. User choice, 2026-12-07
([#130](../harness-improvements/1207-desktop-control-routing.md)); evidence in the
[agent-desktop study](../R&D/agent-desktop-research/reports/agent-desktop%20drives%20Windows%20apps%20well%20headless%20but%20the%20harness%20should%20borrow%20its%20patterns%20not%20install%20it.md)
and the [Playwright CLI study](../R&D/playwright-cli-research/reports/Playwright%20CLI%20is%20cheap%20per%20command%20but%20not%20per%20task%20-%20keep%20it%20for%20agy%20only.md).

## Which tool

| Host | Web page | Windows app |
| :--- | :--- | :--- |
| Codex on Windows | [Direct CLI](#codex-on-windows) for agent-desktop requests in a desktop browser. Otherwise follow the requested browser route. | [Direct CLI](#codex-on-windows) for agent-desktop tasks |
| Claude, terminal `claude` with Code Mode on | Built-in browser; Claude in Chrome when the User asks (`utilizing-tools-claude`) | `agent-desktop` CLI through Bash, headless ([Claude route](#claude-route-agent-desktop-cli-in-code-mode)) |
| Claude, any other session (desktop app, IDE, Code Mode off) | Same as above | Stop and tell the User that Windows-app control runs only in terminal `claude` with Code Mode; go on only as the User answers |
| Antigravity (`agy`) | `playwright-cli` through `run_command`: the browser note in `utilizing-tools-agy` owns the steps | The global `agent-desktop` MCP entry ([agy route](#agy-route-global-agent-desktop-mcp-entry)) |

**Code Mode check.** Run `printenv CLAUDE_CODE_EXPERIMENTAL_CODE_MODE CLAUDE_CODE_ENTRYPOINT`.
Code Mode is on when the first is `1` and the second is `cli` (interactive
terminal) or `sdk-cli` (`claude -p`). The Claude desktop app reports
`claude-desktop` and never runs Code Mode, even with the flag set. Any other
value: ask the User.

## Codex on Windows

When the User selects agent-desktop (including “agent desktop”), call
`agent-desktop` directly in PowerShell. Never substitute Computer Use, an
embedded browser or MCP. For an explicit comparison, follow the Base Harness
`benchmarks/agent-desktop-vs-codex-computer-use/README.md` guide.
Run each named tool independently. Never credit one tool for another's work.

1. Check `Get-Command agent-desktop` and `agent-desktop --version`. Read
   `agent-desktop skills get desktop` and `agent-desktop skills get platform`
   once per session. Stop on missing tooling or policy denial. Report the
   error without installing, elevating or retrying with force.
2. Identify the requested window with `agent-desktop list-windows --app brave.exe`
   (adapt to the target). Inspect only that window with
   `agent-desktop snapshot --window-id <id> -i --compact`. Parse JSON locally.
   If private snapshot storage fails a DACL check, use a fresh state root
   for this process only, preserving the same path across related commands:
   `$env:AGENT_DESKTOP_HOME = Join-Path $env:TEMP ([guid]::NewGuid().ToString())`.
   Stop if that fails. Never weaken existing permissions.
3. Use a current ref with `agent-desktop click '@<snapshot_id>:eN'` and
   refresh after actions. For a new tab, record tab count and existing matches
   first. Use the named browser's New tab control and address bar. For a
   public HTTPS URL when the requested browser is the verified default,
   Windows can also dispatch the URL directly:
   `agent-desktop launch "$env:WINDIR\System32\rundll32.exe" --arg 'url.dll,FileProtocolHandler' --arg 'https://vi.wikipedia.org/'`.
4. Verify title and address in a fresh snapshot. For a new tab verify the
   additional tab and preservation of prior matches. Check before retrying.
   Verify foreground separately via `focus-window --window-id <id>` and
   `list-windows`. A focus failure alone never warrants opening another tab.
   Keep the requested result visible and report any unverified step.

## Claude route: agent-desktop CLI in Code Mode

The CLI keeps each snapshot's JSON (about 10k characters) in the code tool, so a
command costs about 0.6k tokens of context instead of 1.7k (pilot, 2026-12-06).

1. `agent-desktop --version` (1.3.1 is installed globally). When it is missing,
   report it; installing, an MCP entry or `npx skills add` needs the User's
   authority. Steps: [setup](../.agents/skills/desktop-control/setup/README.md).
2. Read `agent-desktop skills get desktop` once per session: the binary's own
   guide to the snapshot and ref loop, matched to its version.
3. Run each command from the code tool, parse its JSON there, and print only what
   the next step needs: window id, refs, the text you verify, `ok`.
4. Loop: `list-windows`; `snapshot --window-id <id> -i --compact`; act by ref
   (`click '@<snapshot_id>:eN'`); snapshot again to verify, because a click
   reports `delivered_unverified`.
5. Snapshot only the windows the task names; other windows can hold the User's
   private text. Close any app the task opened.

Headless only. A refusal (`POLICY_DENIED`) is a stop: report the command and the
refusal to the User. A headless refusal is never retried with `--headed` or
`--force`.

## agy route: global agent-desktop MCP entry

The User keeps the Antigravity global `mcp_config.json` entry
`agent-desktop` with `args: ["mcp", "--headed"]` (2026-12-07). That file is
outside the repository and belongs to the User. Headed means every tool call
has the real mouse and keyboard of the User's desktop and can take the
foreground.

- Before the first action, tell the User which window you will drive.
- Act only on the windows and actions the task names.
- Observe by snapshot text first; a screenshot only for a visual check.
- A refusal is a stop to report, as in the Claude route.

[Harness Index](INDEX.md)
