# Harness Improvement Resource

ID: #260_IMPROVE_HARNESS_1231
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Choose Codex browser and Windows tools per step
CREATED: 2026-12-31
STATUS: completed
REFERENCES:
- docs-harness/DESKTOP-CONTROL.md
- .agents/skills/desktop-control/SKILL.md
- .claude/skills/desktop-control/SKILL.md

## Objective

Select a Codex tool for each UI step, including a transition between web and Windows.

## Purposes

- [x] Let the User specify an outcome without picking every tool.
- [x] Preserve explicit choices and minimize observation overhead.

## Current State

D:/repos/harness-repos/base-harness-repo, main 8e613c9, with browser R&D and
#259 changes pending. The Codex row covers explicit choices but leaves the
default browser undefined. Step 2 expects one route per task. Agent Desktop
1.3.1 is on PATH. Playwright CLI is available in an isolated trial only.
No formal claim or registered input for these paths was found.

## Proposed Improvement

Keep routing in DESKTOP-CONTROL.md and reselect at verified boundaries.
Preserve explicit Agent Desktop behavior. Revisit if host capabilities change.

## Scope

Codex Windows guidance, both desktop-control copies and this record and index.
No global installation, account access or change to other host defaults.

## Progress

2026-12-31. User approved the proposed defaults and requested testing.

## Validation

A fresh worker should distinguish ordinary pages, existing sessions, repeated
tests, native controls, explicit choices and blocked transitions. Verify a local
page result, the corresponding Windows UI state and a repeated browser action.
A successful command without the expected receiver state fails the check.

On 2026-12-31 a fresh worker retrieved both instructions and simulated
the page dropdown, existing session download to Excel, repeat automation,
native browser menu, explicit Agent Desktop page, ambiguous profile and refusal.
All matched the intended routes, including stopping when Playwright was
missing on PATH. Claude Desktop still stops for Windows app control.
No real accounts, downloads or Excel files were used.

Local run dc260 on Windows, same session only. An initial combined setup
command was blocked. A separate loopback server served a disposable button
page. Codex in-app createBrowserTab and listBrowsers both returned
"Local browser access is unavailable for this chat". Built-in and connected
browser actions remain unverified. No profile was substituted.

For the separate repeat automation case, the isolated Playwright CLI 0.1.27
ran open, find Prepare, click, find Dispatch, reload, find, click and find.
Both runs changed Waiting to Dispatch Lime, with a new ref after reload.
Only favicon.ico returned 404. Agent Desktop 1.3.1 status failed the original
private-file DACL check and passed with a fresh process-local state root.
In the temporary Route trial 260 WinForms window, find returned exactly one
Lime button among Lime and Mint. Click reported delivered_unverified.
A fresh exact find confirmed Received Lime. The test session, window and
server closed. Scratch files remain under %TEMP%/dc260 and the temporary
Agent Desktop state root. This proves the local handoff only.

Full harness check, mirrored skill comparison, anchor checks and diff check
passed. No performance claim or change to installed tools.

## Risks

A wrong profile or stale ref could misdirect an action. Verify the destination
before continuing and stop on refusal.

## Decision and Result

Decision: keep. Routing passed the scenario checks. Live coverage is limited to the available routes.
