# Security Advisories & KEV Pulse

> Last updated: **2026-12-31 22:00 UTC** (`2026-12-31T22:34:07Z`)

- **CISA KEV Catalog Size:** 1883 known exploited CVEs
- **Latest GitHub Advisories Tracked:** 15

## Recent CISA Known Exploited Vulnerabilities (KEV)

| Date Added | CVE | Vendor / Product | Summary | Ransomware? |
|---|---|---|---|---|
| 2026-12-31 | [CVE-2026-160777](https://nvd.nist.gov/vuln/detail/CVE-2026-160777) | Halo Service Solutions HaloPSA | Halo Service Solutions HaloPSA Authentication Bypass Using an Alternate Path or Channel Vulnerabili… | Unknown |
| 2026-12-30 | [CVE-2026-107105](https://nvd.nist.gov/vuln/detail/CVE-2026-107105) | Trellix Trellix HX Console | Trellix HX Console Authentication Bypass Using an Alternate Path or Channel Vulnerability | Unknown |
| 2026-12-30 | [CVE-2026-149566](https://nvd.nist.gov/vuln/detail/CVE-2026-149566) | Broadcom VMware vCenter | Broadcom VMware vCenter OS Command Injection Vulnerability | Unknown |
| 2026-12-30 | [CVE-2026-13403](https://nvd.nist.gov/vuln/detail/CVE-2026-13403) | Trellix Trellix HX Console | Trellix HX Console Server-Side Request Forgery Vulnerability | Unknown |
| 2026-12-30 | [CVE-2026-107101](https://nvd.nist.gov/vuln/detail/CVE-2026-107101) | Trellix Trellix HX Console | Trellix HX Console Authentication Bypass by Spoofing Vulnerability | Unknown |
| 2026-12-30 | [CVE-2026-94182](https://nvd.nist.gov/vuln/detail/CVE-2026-94182) | PaperCut PaperCut NG/MF | PaperCut NG/MF Weak Authentication Vulnerability | Unknown |
| 2026-12-30 | [CVE-2026-160616](https://nvd.nist.gov/vuln/detail/CVE-2026-160616) | PaperCut PaperCut NG/MF | PaperCut NG/MF Insufficient Granularity of Access Control Vulnerability | Unknown |
| 2026-12-30 | [CVE-2026-160618](https://nvd.nist.gov/vuln/detail/CVE-2026-160618) | PaperCut NG/MF | PaperCut MF External Control of File Name or Path Vulnerability | Unknown |
| 2026-12-30 | [CVE-2026-160619](https://nvd.nist.gov/vuln/detail/CVE-2026-160619) | PaperCut MF | PaperCut MF Deserialization of Untrusted Data Vulnerability | Unknown |
| 2026-12-29 | [CVE-2026-161211](https://nvd.nist.gov/vuln/detail/CVE-2026-161211) | Validator Nu.Validator | Validator Nu.Validator Improper Control of Generation of Code Vulnerability | Unknown |
| 2026-12-29 | [CVE-2026-52728](https://nvd.nist.gov/vuln/detail/CVE-2026-52728) | pluginsGLPI GenericObject | pluginsGLPI GenericObject Improper Control of Generation of Code Vulnerability | Unknown |
| 2026-12-29 | [CVE-2020-15175](https://nvd.nist.gov/vuln/detail/CVE-2020-15175) | GLPI Project / Teclib GLPI | Teclib GLPI Files or Directories Accessible to External Parties Vulnerability | Unknown |
| 2026-12-29 | [CVE-2026-149358](https://nvd.nist.gov/vuln/detail/CVE-2026-149358) | CAREL boss Supervisors | CAREL boss Supervisors Use of Weak Credentials Vulnerability | Unknown |
| 2026-12-28 | [CVE-2026-152654](https://nvd.nist.gov/vuln/detail/CVE-2026-152654) | SonicWall SMA1000 Appliances | SonicWall SMA1000 Appliances Authentication Bypass Using an Alternate Path or Channel Vulnerability | Unknown |
| 2026-12-28 | [CVE-2026-139968](https://nvd.nist.gov/vuln/detail/CVE-2026-139968) | Six Apart Movable Type | Six Apart Movable Type Code Injection Vulnerability | Unknown |

## Recent GitHub Security Advisories

| Published | GHSA | Severity | Summary |
|---|---|---|---|
| 2026-12-31 | [GHSA-w4g8-mp59-hhc3](https://github.com/advisories/GHSA-w4g8-mp59-hhc3) | `LOW` | Glob: Bypass of childrenIgnored() in GlobWalker.#step() and Processor.processPatterns() for Literal Path Pref… |
| 2026-12-31 | [GHSA-69rp-mmxg-f33g](https://github.com/advisories/GHSA-69rp-mmxg-f33g) | `MEDIUM` | minimatch: DFA cache eviction bypass causes excessive memory retention in minimatch with fixed patterns |
| 2026-12-31 | [GHSA-8862-65x6-997w](https://github.com/advisories/GHSA-8862-65x6-997w) | `HIGH` | ws: DoS via unaborted decompression after payload limit exceeded |
| 2026-12-31 | [GHSA-25qv-j4h4-x525](https://github.com/advisories/GHSA-25qv-j4h4-x525) | `HIGH` | ws: DoS via event loop blocking when parsing WebSocket frames |
| 2026-12-31 | [GHSA-x3pc-7mcg-p4r2](https://github.com/advisories/GHSA-x3pc-7mcg-p4r2) | `MEDIUM` | minimatch cache weight ignores optimizationLevel:2 row expansion, retaining about 50 MB per 144-byte pattern… |
| 2026-12-31 | [GHSA-4v6q-hvv7-49h9](https://github.com/advisories/GHSA-4v6q-hvv7-49h9) | `MEDIUM` | Puma: Memory exhaustion with SSL connections |
| 2026-12-31 | [GHSA-86xc-wrr9-xmmq](https://github.com/advisories/GHSA-86xc-wrr9-xmmq) | `HIGH` | Puma: pumactl does not verify the TLS identity of SSL control servers |
| 2026-12-30 | [GHSA-cpqq-22v3-2wfm](https://github.com/advisories/GHSA-cpqq-22v3-2wfm) | `CRITICAL` | SGLang: Unauthenticated model weight exfiltration and tampering through distributed weight-transfer endpoints… |
| 2026-12-30 | [GHSA-r8xv-p3w3-58q4](https://github.com/advisories/GHSA-r8xv-p3w3-58q4) | `HIGH` | SGLang: `/server_info` discloses the configured API keys (CVE-2026-15977) |
| 2026-12-30 | [GHSA-ph72-6qx5-m2gq](https://github.com/advisories/GHSA-ph72-6qx5-m2gq) | `MEDIUM` | Glob: includeChildMatches:false ignore pattern built from unescaped directory name leaks children and suppres… |
| 2026-12-30 | [GHSA-7r39-x8rp-x2hf](https://github.com/advisories/GHSA-7r39-x8rp-x2hf) | `CRITICAL` | debug: Remote debugger cookie is not checked for some kinds of clients |
| 2026-12-30 | [GHSA-wg5r-4h8f-3w25](https://github.com/advisories/GHSA-wg5r-4h8f-3w25) | `CRITICAL` | debug: Remote rdbg cookie can be bypassed by sending the unauthenticated '-' sentinel |
| 2026-12-30 | [GHSA-w7p6-25gg-jppr](https://github.com/advisories/GHSA-w7p6-25gg-jppr) | `HIGH` | ws: DoS via uncaught TypeError when parsing WebSocket frames |
| 2026-12-30 | [GHSA-rx28-c24h-x234](https://github.com/advisories/GHSA-rx28-c24h-x234) | `HIGH` | ws: Memory exhaustion DoS via retained backing buffers |
| 2026-12-30 | [GHSA-c2rc-mfgr-7g6v](https://github.com/advisories/GHSA-c2rc-mfgr-7g6v) | `MEDIUM` | Glob: Absolute `ignore` pattern silently bypassed when the `root` path contains a literal backslash on POSIX |

---
*Data sources: [CISA KEV Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) & [GitHub Advisory Database](https://github.com/advisories).*
