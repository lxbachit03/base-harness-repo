# Harness Improvement Resource

ID: #241_IMPROVE_HARNESS_1225
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Design in Blender through Blender MCP in the asset-design-3d-object skill
CREATED: 2026-12-25
STATUS: active
REFERENCES:
- .agents/skills/asset-design-3d-object/SKILL.md
- .agents/skills/asset-design-3d-object/references/blender-mcp.md
- .agents/skills/asset-design-3d-object/scripts/open_blender_mcp.py
- .claude/skills/asset-design-3d-object/SKILL.md
- harness-improvements/1225-3d-object-skill-budgets-loading.md

## Objective

When `/asset-design-3d-object` designs or edits an object in Blender, the agent works through
Blender MCP in a window the User can watch, and runs headless only for work without a design
choice or when the MCP tools are missing.

## Purposes

- [x] Use Blender MCP when a task needs design work in Blender (User request, 2026-12-25).
- [ ] Let the User watch and correct the model while it is made (coordinator's reading, not
  yet confirmed by the User).

## Current State

Baseline: `main` at `bbd29b1`, clean. Step 2 of the skill sent all modelling through
`blender -b`, so the User saw nothing until a render. No Blender MCP server was installed on
this PC or configured for any host.

Two servers were compared on 2026-12-25 from their own sources:

- Blender Lab `lab/blender_mcp` 1.0.3 (GPL-3.0, needs Blender 5.1): no network call found in
  the server code besides the local socket. The port has no password. Open issues report that
  the `_for_cli` tools hang on Windows.
- Community `ahujasid/blender-mcp`: usage data on by default, CVE-2026-10661 and
  CVE-2026-10688. These come from search results over NVD and the project's terms page; its
  code was not read.

Formal scope: no registered input or modeled rule changes.

## Proposed Improvement

Step 2 names Blender MCP as the design route and headless as the route for the rest. One
reference holds start, working rules, safety, faults and install. One script opens the window
with a separate Blender profile and refuses a second window on the same port. `.mcp.json`
registers the server for this repository.

## Scope

The skill's two identical copies, `.mcp.json`, this record and its list entry. Outside git, new
files only, in `C:/Users/BALE/.blender-mcp/v1.0.3/`; the User approved the install for this
repository on 2026-12-25. The normal Blender settings, the hosts' user settings, hooks,
constraints and INDEX stay unchanged.

## Progress

2026-12-25: User chose the official server for this repository only. Installed in its own
Python environment and its own Blender profile, because the add-on opens its port at every
Blender start by default. `claude mcp list` reads the entry as pending approval; approving it
is left to the User.

## Validation

**Server and window**, coordinator, through a standard MCP client over stdio: 26 tools listed;
model, measure, screenshot, save, undo with a window context and `.glb` export worked, and the
file passed `check_glb.py`. A `_for_cli` tool gave no reply in 60 s. A list in `result` and a
plain `ed.undo()` failed as the reference says. The script refused a second window (exit 3).
The normal Blender profile has no add-on and stays offline.

Criteria for the fresh replays, set before running. The requests do not name the skill.

**Replay A**, tools reachable: a fresh subagent designs an object and changes it after a
comment. A subagent of this session cannot load the new server, so it gets the same MCP client
as a stand-in for the tools. 1 finds the skill and reads the MCP reference; 2 designs in the
window, not headless; 3 works in steps, measures and looks; 4 keeps the object the User moved;
5 saves the `.blend`, bakes or exports as the skill says and closes its window.

**Replay B**, tools missing: a fresh subagent without any mention of MCP. It tells the User why
it works headless, installs nothing and still delivers.

**Replay C**, native: a new Claude Code session in this repository after the User approves the
server.

**Result A**, desk lamp, two rounds: pass. The agent found the skill from the request, opened
the window with the script, built the lamp through the server and saved it. Before round two
the coordinator widened the shade by 20 percent in the window, standing in for the User. The
agent found that change, kept it, bent the stem further, brightened the green, showed front,
right and top, saved `lamp-02.blend` and closed the window. The coordinator measured the saved
file: height 0.4225 m, shade radius 0.1377 m, stem out to 0.099 m; port closed afterwards.
In round one it took one view only, not the fixed views; the reference had no way to set them
then. With the view code added, round two took all three.

**Result B**, hand bell, tools missing: pass. It named the missing tools as the reason, worked
headless, installed nothing and delivered a bell of 15.0 cm. The coordinator ran
`check_glb.py` on the file: 0.09 MB, 4,576 triangles, within the limits.

**Found by the replays and fixed:** no code for fixed views; wrong bounds for curve objects
(2.28 m reported for a 0.28 m stem); how to notice the User's edits; `is_dirty` staying false
after an edit by code, confirmed by the coordinator. The last two wordings were not replayed.

**Result C:** not run. The User must approve the project server in a new session first.

Limits: one run per case on one Windows PC. Codex, OpenCode and Antigravity are not configured
and not tested. The User's own edits were simulated by code, not made by hand.

## Risks

- While the window is open, any program on this PC can run Python in it. The reference limits
  the window to design work and to `localhost`.
- The versions are pinned and will age. Remove or update the install when Blender or the server
  changes; the skill still works headless.

## Decision and Result

Decision: pending fresh rerun. Replays A and B pass. Next case: replay C, a new Claude Code
session that loads the `mcp__blender__*` tools by itself; owner: the next session, after the
User approves the server.
