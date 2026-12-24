# REA (morluto/rea): maturity, licence, security and legal limits

Read 2026-12-24 at commit [`2dc96f4`](https://github.com/morluto/rea/commit/2dc96f471e95f03821e564792bc8c75a94d83618). Sources: GitHub, npm and OpenSSF APIs, policy files at that commit, press and law pages. The legal part is general information, not legal advice.

## 1. How mature is it?

### Takeaway
REA is very active and very popular, but young. It changes fast. Pin an exact version.

### Cited Findings
- **Age and popularity**: created 2026-04-14; 509,647 stars and 121,268 forks on 2026-12-24. — [GitHub API](https://api.github.com/repos/morluto/rea)
- **Star doubts**: an independent reviewer called the popularity figures "unusual" at 314,700 stars. — [jacar.es](https://jacar.es/en/rea-reverse-engineering-mcp-coding-agents/), 2026-10-18
- **Open work**: `open_issues_count` 1,139, made of 591 issues and 548 pull requests, 2026-12-24. — [GitHub API](https://api.github.com/repos/morluto/rea), [issue search](https://api.github.com/search/issues?q=repo:morluto/rea+type:issue+state:open)
- **Releases**: 45 GitHub releases since 2026-07-12; 7.0.0 on 2026-11-30, 7.1.0 on 12-09, 7.2.0 on 12-17. — [releases](https://github.com/morluto/rea/releases)
- **npm**: 39 versions, 1 maintainer account. — [npm registry](https://registry.npmjs.org/rea-agents), 2026-12-24. 1,235,341 downloads from 2026-11-24 to 12-23. — [npm downloads](https://api.npmjs.org/downloads/point/2026-11-24:2026-12-23/rea-agents)
- **Contributors**: among the top 100, `morluto` has about 38% of commits and `vincentkoc` about 24%. — [contributors API](https://api.github.com/repos/morluto/rea/contributors?per_page=100), 2026-12-24
- **Tests**: 4,637 test or spec files at the commit read. Local count, 2026-12-24.

### Inferences
- Inference: control rests mainly with two people, under a personal account.

### Gaps
- Whether the stars are organic was not determined.

## 2. Licence and supply chain

### Takeaway
The licence is easy to accept. Release hygiene is good. The package is large and runs with the user's permissions.

### Cited Findings
- **Licence**: MIT; bundled parts keep their own licences. — [LICENSE](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/LICENSE), [third-party notices](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/THIRD_PARTY_NOTICES.md)
- **OpenSSF Scorecard**: 9 out of 10; Branch-Protection 3, SAST 7, Vulnerabilities 9, CII badge 0. — [Scorecard API](https://api.securityscorecards.dev/projects/github.com/morluto/rea), 2026-12-24
- **Provenance**: npm releases come from GitHub Actions with SLSA provenance; `npm audit signatures` passed for 6.7.0 in an independent check. — [npm registry](https://registry.npmjs.org/rea-agents), [jacar.es](https://jacar.es/en/rea-reverse-engineering-mcp-coding-agents/)
- **Advisories**: none published on GitHub. — [advisories API](https://api.github.com/repos/morluto/rea/security-advisories), 2026-12-24
- **Not a sandbox**: "REA is not a general-purpose sandbox or a multi-tenant authorization service." It runs with the host process's permissions, and the policy advises an isolated account or VM for hostile targets. — [SECURITY.md](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/SECURITY.md)
- **Fixes**: only the latest version gets security fixes. — [SECURITY.md](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/SECURITY.md)

### Inferences
- Inference: pinning and "only the latest gets fixes" pull against each other. A long-lived install needs regular upgrades.

### Gaps
- No full code audit was made.

## 3. What data leaves the machine?

### Takeaway
REA says it uploads nothing. What the agent reads still goes to the model provider. Browser capture can also store session data on disk.

### Cited Findings
- **No upload**: self-reported. — [REA FAQ](https://rea.tools/faq/)
- **Telemetry**: a search of `src` for five common telemetry names showed no analytics client in the first 25 hits. Local search, 2026-12-24.
- **Outbound calls seen**: npm update check, source-map fetches, Hopper download and tool connections. — [updateNotice.ts](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/src/cli/updateNotice.ts), local search of `src`
- **Browser access**: "CDP gives deep access to the selected browser profile", so the guide says to use a dedicated profile. — [browser observation](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/guides/web/browser-observation.md)

### Inferences
- Inference: never attach REA to the User's daily Chrome profile.

### Gaps
- Network traffic of a real run was not measured.

## 4. Legal limits when studying a third-party site or app

### Takeaway
Studying behaviour and writing new code is the safer path. Copying code, assets or a full interface is not. Terms of service and access controls set further limits.

### Cited Findings
- **REA's own policy**: no support for bypassing DRM, licence checks, bot protection or authentication, nor for "copying proprietary software or reproducing its protected code and assets". — [DISCLAIMER.md](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/DISCLAIMER.md)
- **Vietnam**: the 2005 IP Law protects computer programs in source or machine code (Article 22), and lists copying, unauthorised derivative works and disabling technical protection as infringements (Article 28). — [Article 22](https://hethongphapluat.com/luat-so-huu-tri-tue-2005/dieu-22), [Article 28](https://hethongphapluat.com/luat-so-huu-tri-tue-2005/dieu-28)
- **EU**: a review of Directive 2009/24/EC says a lawful user may study how a program works, and may decompile only what interoperability needs. Secondary source. — [jacar.es](https://jacar.es/en/rea-reverse-engineering-mcp-coding-agents/)
- **US**: contracts and terms can restrict reverse engineering; the EFF advises legal counsel for risky cases. — [EFF FAQ](https://www.eff.org/issues/coders/reverse-engineering-faq)
- **Reception**: press coverage is critical of app cloning. — [404 Media](https://www.404media.co/reverse-engineer-anything-is-the-new-wild-west-of-ai/), 2026-10-20

### Inferences
- Inference: a safe workflow has two steps. First write a behaviour description with evidence. Then write new code from that description, with the User's own assets and brand.

### Gaps
- The Vietnamese text read is the 2005 version. Law 07/2022/QH15 amended it, and the current wording was not checked.
- The directive text on EUR-Lex and legislation.gov.uk could not be read (empty 202 responses).
- Trade dress, design rights and database rights were not studied.
