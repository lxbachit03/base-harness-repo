# Vibe Check MCP (PV-Bhat/vibe-check-mcp-server) maturity, licensing and release integrity

Read 2026-12-31. All observations and counts below are as of that date. Compared the [source snapshot] at `ed8452f` ([manifest], 2.9.0) with [npm] and the [published archive] (2.7.6). This was a static review of the shallow clone, public APIs and archive contents. No software was installed or run for this note.

## 1. Who maintains the software, and what may the Harness reuse?

### Takeaway

The project is in maintenance mode. Releases depend heavily on one account. The MIT license permits reuse with a notice requirement.

### Cited Findings

- **Activity.** [GitHub metadata] records creation on 2025-03-22, 506 stars and 67 forks. It shows a repository push on 2026-11-01. The [main history] still ends on 2026-08-20 at [the merge of security updates] and reports 282 commits through its pagination header. The [open pull requests] include later dependency updates.
- **Stewardship.** [GitHub contributors] credits PV-Bhat with 257 of 273 contributions summed across the 11 listed accounts. This count excludes contributions that GitHub does not attribute to those accounts. [npm] lists one maintainer, `pv-bhat`. The [README] says feature development has ended. The [security policy] promises security updates only to the latest release.
- **Usage.** [npm download data] records 646 package downloads from 2026-11-30 through 2026-12-29. The [README] claim of more than 5,000 monthly Smithery calls is self-reported. Downloads cannot establish calls or unique users.
- **License.** The [MIT license] names PV Bhat, copyright 2025. It permits use, modification and redistribution. Copies or substantial portions must include the copyright and permission notices. The software comes without warranty. [npm metadata] also specifies MIT.

### Inferences

- **Inference.** Maintenance depends on a small group. If adopting code, keep the license with it and assign a local owner to review releases and security updates.

### Gaps

- Account counts cannot establish private write access, succession plans or guaranteed response times. No independent Smithery usage data was available in the reviewed evidence.

## 2. Which build does a user actually receive?

### Takeaway

The source, npm and the official MCP Registry point to different versions. Even the source installer creates an unversioned npm command for stdio. A source trial therefore needs an explicit path to the reviewed executable.

### Cited Findings

- **Source.** The [manifest] and [server descriptor] name 2.9.0. The [changelog] dates it 2026-07-25 and says the 2026-06-12 version 2.8.1 shipped the March fixes to npm.
- **Published versions.** The [npm] version list contains seven entries ending with 2.7.6 on 2025-11-06. Neither 2.8.0, 2.8.1 nor 2.9.0 appears. The exact 2.9.0 registry lookup returned HTTP 404. [GitHub releases] and [remote tags] also end at v2.7.6. The tag returned by `git ls-remote --tags` matches the [npm metadata] field `gitHead`, [74659fb]. The [official MCP Registry] instead marks its descriptor 1.0.0 from 2025-09-18 as latest. It names npm 2.5.1 and a placeholder `YOUR_API_KEY`.
- **Archive.** The SHA-512 digest computed in memory over the [published archive] matched [npm metadata]. Its 25 files include the compiled CLI, server, license and manifest. There is no shrinkwrap. The published manifest declares SDK `^1.16.0` and Express `^4.19.2`. The [source manifest][manifest] declares SDK `^1.29.0` and Express `^5.2.1`.
- **Launcher.** The [source installer], [README quickstart] and the [published archive] at `build/cli/index.js` lines 275–285 use unversioned `npx -y @pv-bhat/vibe-check-mcp`. [npm execution rules] allow a local match. Otherwise npm can fetch the package into its cache.

### Inferences

- **Inference.** A fresh registry lookup can select the older published software. A local match can change the result. Record the binary path and actual version in each trial. Check generated client entries before use.
- **Inference.** The archive digest confirms byte consistency with registry metadata. It cannot establish a reproducible source build. Pin the reviewed artifact and inspect the actual resolved dependencies separately.

### Gaps

- No independent rebuild or publisher attestation verification was performed. The registry evidence contradicts the publication claim but does not establish the cause.

## 3. What evidence supports the test and security claims?

### Takeaway

The pinned commit passed upstream Linux CI on 2026-08-20. Later HTTP advisories affect the locked SDK version. Their applicability depends on the transport and application controls.

### Cited Findings

- **Checks.** [GitHub recorded a successful CI run] on 2026-08-20. The [CI workflow] uses Ubuntu and Node 20. It builds, runs Vitest, checks the CLI, dry-runs both transports and runs the [security script]. The script checks production dependencies for high or critical advisories and scans source patterns. The [release workflow] runs coverage separately.
- **Scope.** Counting `tests/**/*.test.ts` in the [test tree] gives 24 files. [Vitest configuration] sets an 80% line threshold, excluding `vibeLearn.ts` and `vibeDistil.ts`. The [HTTP integration tests] check browser origins, Host validation, body limits and fallback behavior. The [provider tests] stub provider calls.
- **Dependencies.** The [source lockfile] has 290 package entries excluding the root, 173 without a development flag. All 290 specify npm registry URLs and SHA-512 integrity fields. The locked SDK is 1.29.0. The [repository advisory feed] has no published entries. The [changelog] reports resolving 10 advisories in July 2026, six high. This is a historical, self-reported count.
- **Later advisories.** On 2026-10-15 GitHub published two high-severity SDK advisories. The locked version falls within both affected ranges. [GHSA-f897-62hf-6gxq] covers HTTP size and batch limits, fixed in SDK 1.30.1. [GHSA-46jr-4wx8-v453] covers validation memory use. SDK 1.32.0 adds an opt-in control for `McpServer`. This project uses the [lower-level Server]. [PR 117] proposing an SDK update and input bounds remained open.
- **Transport.** The [published archive] at `build/index.js` lines 282–290 defaults to wildcard CORS. The [source HTTP controls] default to loopback origins and Host values with a `100kb` JSON limit. The [source listener] and published listener at line 356 omit a bind hostname. [Node networking documentation] specifies an unspecified interface address in that case. The [security policy] disclaims built-in HTTP authentication.
- **Override.** The [manifest] overrides `@hono/node-server` to `^2.0.11` and the [source lockfile] resolves 2.0.11. [npm override rules] restrict this to the root project. The [security policy] says the SDK range `^1.19.9` cannot reach a fix. The [updated Hono advisory] now lists 1.19.15 as patched as well as 2.0.5. The policy also says the affected static-file middleware is unused.

### Inferences

- **Inference.** Prefer stdio for a local evaluation. The cited SDK HTTP advisories do not establish a stdio exposure. Before any HTTP deployment, verify listener isolation, authentication, dependency updates and application input limits.
- **Inference.** Refresh the dependency assessment against the exact tree selected for deployment. A passing historical check cannot settle the current dependency status. A package range alone cannot identify the versions on a fresh npm installation.

### Gaps

- This review did not run a local audit, test suite, live provider call or network probe. The version matches establish review priorities. They do not prove exploitability or quantify the current audit total.

[source snapshot]: https://github.com/PV-Bhat/vibe-check-mcp-server/tree/ed8452f2d626011526b0c62f7be7d0a6f67794c1
[manifest]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/package.json
[npm]: https://registry.npmjs.org/@pv-bhat/vibe-check-mcp
[published archive]: https://registry.npmjs.org/@pv-bhat/vibe-check-mcp/-/vibe-check-mcp-2.7.6.tgz
[GitHub metadata]: https://api.github.com/repos/PV-Bhat/vibe-check-mcp-server
[main history]: https://api.github.com/repos/PV-Bhat/vibe-check-mcp-server/commits?per_page=1
[the merge of security updates]: https://github.com/PV-Bhat/vibe-check-mcp-server/commit/ed8452f2d626011526b0c62f7be7d0a6f67794c1
[open pull requests]: https://api.github.com/repos/PV-Bhat/vibe-check-mcp-server/pulls?state=open&per_page=100
[GitHub contributors]: https://api.github.com/repos/PV-Bhat/vibe-check-mcp-server/contributors?per_page=100
[README]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/README.md#L1-L26
[security policy]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/SECURITY.md
[npm download data]: https://api.npmjs.org/downloads/point/2026-11-30:2026-12-29/@pv-bhat/vibe-check-mcp
[MIT license]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/LICENSE
[npm metadata]: https://registry.npmjs.org/@pv-bhat/vibe-check-mcp/2.7.6
[server descriptor]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/server.json
[changelog]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/CHANGELOG.md
[GitHub releases]: https://api.github.com/repos/PV-Bhat/vibe-check-mcp-server/releases?per_page=100
[remote tags]: https://github.com/PV-Bhat/vibe-check-mcp-server/tags
[74659fb]: https://github.com/PV-Bhat/vibe-check-mcp-server/commit/74659fb579c9d4f8abc669e04779fb77326455ee
[official MCP Registry]: https://registry.modelcontextprotocol.io/v0.1/servers/io.github.PV-Bhat%2Fvibe-check-mcp-server/versions/latest
[source installer]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/cli/index.ts#L367-L383
[README quickstart]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/README.md#L59-L93
[npm execution rules]: https://docs.npmjs.com/cli/v11/commands/npm-exec/#description
[GitHub recorded a successful CI run]: https://github.com/PV-Bhat/vibe-check-mcp-server/actions/runs/32367384989
[CI workflow]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/.github/workflows/ci.yml
[security script]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/scripts/security-check.cjs
[release workflow]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/.github/workflows/release.yml
[test tree]: https://github.com/PV-Bhat/vibe-check-mcp-server/tree/ed8452f2d626011526b0c62f7be7d0a6f67794c1/tests
[Vitest configuration]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/vitest.config.ts
[HTTP integration tests]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/tests/server.integration.test.ts
[provider tests]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/tests/llm.test.ts#L1-L20
[source lockfile]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/package-lock.json
[repository advisory feed]: https://github.com/PV-Bhat/vibe-check-mcp-server/security/advisories
[GHSA-f897-62hf-6gxq]: https://github.com/advisories/GHSA-f897-62hf-6gxq
[GHSA-46jr-4wx8-v453]: https://github.com/advisories/GHSA-46jr-4wx8-v453
[lower-level Server]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/index.ts#L74
[PR 117]: https://github.com/PV-Bhat/vibe-check-mcp-server/pull/117
[source HTTP controls]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/httpSecurity.ts
[source listener]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/index.ts#L485
[Node networking documentation]: https://nodejs.org/api/net.html#serverlistenport-host-backlog-callback
[npm override rules]: https://docs.npmjs.com/cli/v11/configuring-npm/package-json/#overrides
[updated Hono advisory]: https://github.com/advisories/GHSA-frvp-7c67-39w9
