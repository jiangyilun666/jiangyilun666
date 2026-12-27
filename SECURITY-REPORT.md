# Security Baseline — 14 repositories (self-assessment)

**Date:** 2026-12-21 · **Owner:** [@jiangyilun666](https://github.com/jiangyilun666) · **Scope:** 14 public repositories
**Status:** automated hardening + self-assessment. **This is not a third-party audit, penetration test, certification, or LLM red-team.** Every number below is reproducible from each repository's `security/reproduce.sh` and the linked GitHub Actions runs.

See also: [SECURITY.md](https://github.com/jiangyilun666?tab=repositories) in each repository for the private reporting channel and honest boundaries; OpenSSF Scorecard badges are in each repository's README.

---

## 1. What was enabled

All 14 repositories were checked via GitHub API on 2026-12-21 (all public, owner has admin). Changes were applied via the GitHub REST API and normal commits; **nothing was force-pushed and no git history was rewritten**.

| Control | Before | After | Notes |
| --- | --- | --- | --- |
| Secret scanning | 14/14 | 14/14 | already enabled before this pass |
| Push protection | 14/14 | 14/14 | already enabled before this pass |
| Private vulnerability reporting (PVR) | 6/14 | **14/14** | remaining 8 enabled 2026-12-21 |
| Dependabot alerts | 0/14 | **14/14** | via `vulnerability-alerts` API |
| Dependabot security updates | 0/14 | **14/14** | via `automated-security-fixes` API |
| CodeQL default setup | 0/14 | **14/14** | configured; runs on push/PR; initial analyses succeeded |
| Branch protection | 0/14 | **14/14** | 1 required approval, stale-review dismissal, conversation resolution, no force-push/delete, `enforce_admins=false` (owner/admin bypass retained); default branch `main`, and `root` for `mcp-tool-poisoning-audit` |
| `SECURITY.md` | 8/14 | **14/14** | 6 created; reporting sections aligned; public fallback email `3688079239@qq.com` |
| `.github/dependabot.yml` | 0/14 | **14/14** | grouped weekly updates; `github-actions` everywhere, `npm` for JS repos, `pip` for Python repos |
| OpenSSF Scorecard workflow | 0/14 | **14/14** | pinned `scorecard-action` v2.6.0, `publish_results: true`, SARIF upload |
| Reproducible security scan workflow | 0/14 | **14/14** | `.github/workflows/security.yml`; public workflow artifacts kept 14 days |
| GitHub Actions pinned to commit SHAs | partial | **all tracked workflows** | plus top-level `permissions` added where missing |

> Branch protection caveat, stated honestly: `enforce_admins=false` means the owner/admin can still bypass required reviews (direct pushes by the maintainer remain possible). It protects against non-admin force-pushes/deletions and requires PR review for non-admin contributors. This was intentional for a solo-maintained project; it is not "enforced for admins".

---

## 2. OpenSSF Scorecard (third-party signal)

Scores below are the public **OpenSSF Scorecard** results (18 checks) as returned by `https://api.securityscorecards.dev` on 2026-12-21, **after** the post-baseline Dependabot merges. Badges in each README point to the same data.

| Repository | Score | SAST | Branch-Protection | Security-Policy | Pinned-Deps | Vulnerabilities |
| --- | --- | --- | --- | --- | --- | --- |
| [agent-contract](https://github.com/jiangyilun666/agent-contract) | 6.4 | 10 | -1 | 10 | 4 | 10 |
| [agent-deal](https://github.com/jiangyilun666/agent-deal) | 6.6 | 10 | -1 | 10 | 3 | 10 |
| [agent-sandbox](https://github.com/jiangyilun666/agent-sandbox) | 6.8 | 10 | -1 | 10 | 5 | 10 |
| [agent-supply](https://github.com/jiangyilun666/agent-supply) | 6.5 | 10 | -1 | 10 | 5 | 7 |
| [omni](https://github.com/jiangyilun666/omni) | 6.6 | 6 | -1 | 10 | 7 | 9 |
| [omni-guard](https://github.com/jiangyilun666/omni-guard) | 7.1 | 10 | -1 | 10 | 10 | 10 |
| [omni-receipt](https://github.com/jiangyilun666/omni-receipt) | 7.1 | 10 | -1 | 10 | 10 | 10 |
| [omni-trust](https://github.com/jiangyilun666/omni-trust) | 7.1 | 10 | -1 | 10 | 10 | 10 |
| [omni-model-sign](https://github.com/jiangyilun666/omni-model-sign) | 7.1 | 10 | -1 | 10 | 10 | 10 |
| [omni-connector-contract](https://github.com/jiangyilun666/omni-connector-contract) | 7.1 | 10 | -1 | 10 | 10 | 10 |
| [omni-evidence-demo](https://github.com/jiangyilun666/omni-evidence-demo) | 7.1 | 10 | -1 | 10 | 10 | 10 |
| [trustgate](https://github.com/jiangyilun666/trustgate) | 6.8 | 10 | -1 | 10 | 10 | 10 |
| [mcp-tool-poisoning-audit](https://github.com/jiangyilun666/mcp-tool-poisoning-audit) | 6.4 | 0 | -1 | 10 | 10 | 10 |
| [jiangyilun666.github.io](https://github.com/jiangyilun666/jiangyilun666.github.io) | 6.1 | 0 | -1 | 10 | 10 | 10 |

**Do not read a 7.1 as "mostly secure" or a 0 as "no controls".** The low/inconclusive checks are structural and explained:

- **Branch-Protection `-1` (inconclusive)**: Scorecard's action token cannot read legacy branch protection for these repositories (`internal error: some github tokens can...`). Branch protection **is enabled** on all 14 (verified via GitHub API; see §1). The `-1` is a Scorecard measurement limitation, not absence of protection; we did not add a broad PAT to the public workflow to make the number look better.
- **SAST**: after the post-baseline PR merges, Scorecard now detects SAST and scores **10** on 11 repositories (agent-contract, agent-deal, agent-sandbox, agent-supply, omni-guard, omni-receipt, omni-trust, omni-model-sign, omni-connector-contract, omni-evidence-demo, trustgate), **6** on `omni`, and **0** on `mcp-tool-poisoning-audit` and the static site (`jiangyilun666.github.io`). CodeQL default setup is configured and its analyses complete on all 14. Before those PRs the check reported `no SAST tool detected` / `no pull requests merged`; the earlier baseline values in this report were stale. This is now a detected control, not a gap, on the 11+1 repos.
- **Security-Policy**: 10/10 on all repos (PVR + SECURITY.md + fallback email). 
- **Pinned-Dependencies**: 10/10 where the only dependencies are pinned Actions; lower on repos whose CI runs `pip install`/`npm install` commands that are not hash-pinned (the Actions themselves are pinned to SHAs). Hash-pinning every Python/npm install is a separate supply-chain project; not done here.
- **Vulnerabilities `9` on `omni`**: OpenSSF's current snapshot finds **one** open advisory (`plist 3.1.0`, build-time electron-builder; upstream-blocked, see §3.1). `9` (not `10`) reflects that single advisory; the previous `0` reflected 33+ open advisories. This is a real deduction, not a clean bill.
- **Vulnerabilities `7` on `agent-supply`**: flags `examples/requirements/insecure-requirements.txt`, a deliberately insecure example fixture (see §3).
- **Maintained 0 / Contributors 0 / Code-Review 0 / Fuzzing 0 / CII-Best-Practices 0 / Signed-Releases -1 / Packaging -1**: these repos are young (<90 days), solo-maintained, with **no externally approved reviews** (PR merges were admin/self-merged), no signed releases, no fuzzing campaign and no CII badge. We did not manufacture these; they are real open work.
- The scores **improved** from the pre-hardening run (e.g. omni 4.2→6.6, omni-* 5.3→7.1, trustgate 5.6→6.8) through PVR, CodeQL, SECURITY.md, dependabot.yml, pinned Actions, branch protection, the post-baseline Dependabot PR merges, the vitest 4 migration and the targeted tar/minimatch/semver overrides (the values above include all of those). We report both the improvement and the remaining ceilings.

---

## 3. Local scan results (5 tools)

**Toolchain (pinned):** semgrep 1.190.0 (`p/security-audit`), gitleaks 8.30.1 (full git history + working tree, redacted), trivy 0.77.0 (vuln + misconfig; secrets left to gitleaks), osv-scanner 2.8.0, pip-audit 2.10.1 (isolated venv). Every repository has `security/reproduce.sh`; CI runs the same script (`Security scan`) weekly/on push; artifacts kept 14 days. Install script verifies SHA-256 of downloaded binaries.

| Repository | semgrep | gitleaks (after triage) | trivy | osv-scanner | pip-audit | Open items |
| --- | --- | --- | --- | --- | --- | --- |
| agent-contract | 0 | 0 | 0 | N/A (no lockfile) | 0 | — |
| agent-deal | 0 | 0 (raw 702, all DIDs/fixtures) | 0 | N/A | 0 | history contains old `pytest-of-*` artefacts (no secrets; not rewritten) |
| agent-sandbox | 5 warnings (reviewed) | 0 (raw 10, test tokens) | 0 | N/A | 0 | semgrep warnings accepted by design |
| agent-supply | 0 | 0 (raw 1, test DID) | 0 | 6 / 2 pkgs in intentional insecure fixture | 0 | deliberate example fixture only |
| omni | 0 | 0 | 0 | **1 / 1 pkg — open** | N/A | **`plist 3.1.0` only** (81→33→1; build-time electron-builder, upstream-blocked; see below) |
| omni-guard | 0 | 0 (raw 1, test fixture) | 0 | N/A | N/A | — |
| omni-receipt | 0 | 0 (raw 41, public test vectors) | 0 | N/A | N/A | — |
| omni-trust | 0 | 0 | 0 | N/A | N/A | — |
| omni-model-sign | 0 | 0 | 0 | N/A | N/A | — |
| omni-connector-contract | 0 | 0 | 0 | N/A | N/A | — |
| omni-evidence-demo | 0 | 0 | 0 | N/A | N/A | — |
| trustgate | 0 | 0 | 0 | N/A | N/A | — |
| mcp-tool-poisoning-audit | 2 (deliberate poisoned sample) | 0 | 0 | N/A | N/A | sample findings expected |
| jiangyilun666.github.io | 0 | 0 | 0 | N/A | N/A | — |

"N/A (no lockfile)" is not a clean bill of health, but the dependency surface is smaller than it looks: **only `omni` has a real dependency tree** (React/Electron/Vite/Vitest) and it already has a committed `pnpm-lock.yaml` (updated by the Electron upgrade). Every other JS repository has **no `dependencies`/`devDependencies`** in `package.json` (0 packages), and the four Python repositories declare **`dependencies = []`** — only dev tools (`pytest`, `ruff`, `mypy`, etc.) are declared as ranges and managed by Dependabot. No meaningless empty lockfile was added for zero-dependency repos; if a dependency is added later, add a lockfile and wire it into CI. `pnpm-workspace.yaml` now also carries pnpm 12's `overrides` (pnpm 12 no longer reads `pnpm.overrides` from `package.json`). Python `pip-audit` still audits the resolved install environment.

### 3.1 `omni` — 81 → 33 → 1: vitest 4 + targeted overrides; `plist` upstream-blocked

Progression of open OSV advisories on `omni` (public `Security scan` artifacts, gitleaks stayed 0 throughout):

| Point on 2026-12-21/22 | OSV advisories | Packages |
| --- | --- | --- |
| baseline (Electron 33) | 81 | 10 |
| after Electron 42 (#2) | 33 | 8 |
| after vitest 4 (#1, commit `76ec845`) | 28 | 5 (minimatch ×2, plist, semver, tar) |
| after overrides (#6, commit `fa914a1`) | **1** | **plist 3.1.0** (GHSA-rwwr-mcmf-whxp) |

What was done:

- **vitest 3.2.7 → 4.1.12** (PR #1): fixed the migration issues Dependabot's PR had — vitest 4 removed the `basic` reporter, used by `test:e2e*` scripts and `tools/gen-machines.mjs`; those now use `dot`. Local `typecheck`, **961 tests**, `e2e:mock`, docs/machines and `vite build` pass; PR CI (verify / e2e / a11y / secret scanning) green; merged as `76ec845`. Vitest 4 removes the old `@vitest/mocker`, `tinypool` and `vitest` advisories.
- **Targeted overrides** in `pnpm-workspace.yaml` (PR #6, `fa914a1`): `semver@7.7.4 → 7.8.6`, `tar@7.5.24 → 8.1.12`, `minimatch@9.0.9/10.2.6 → 11.0.20`. Locally: `app-builder-lib`, `@electron/universal` and `node-gyp` load; tar 8 / minimatch 11 API smoke tests pass; full local suite + `e2e:mock` + `vite build` pass; PR CI (verify / e2e / a11y) green; merged as `fa914a1`.
- **Desktop startup regression**: launched Electron 42 with Playwright against the production build (`OMNI_LOAD_BUILD=1`): window loaded `dist/index.html#main`, title `Omni`, first screen screenshot inspected (saved in the repo at `security/desktop-smoke-2026-12-22.png` in `omni`). This is an automated launch + human screenshot check, **not** a full manual interaction regression.
- Not verified: full `electron-builder --dir` packaging hung on tool downloads in this network (electron-builder cache/winCodeSign), so installer-level packaging under tar 8/minimatch 11 is **not** proven by this pass; the module/API smoke tests and the CI suite are the evidence we have. This limitation is stated rather than hidden.

What remains open:

- **`plist 3.1.0` — GHSA-rwwr-mcmf-whxp** (uncontrolled recursion in the binary property-list parser). Upstream `electron-builder 26.18.0` / `app-builder-lib 26.18.0` pins plist 3.1.0; the fixed `plist 5.0.1` is **ESM-only** (`type: module`, import-only exports), while app-builder-lib loads it with CJS `require("plist")`. Overriding it would break the build; there is no newer electron-builder. Impact is limited to build-time macOS plist parsing, not runtime. 
- **`glob 7.2.3`** stays because `@electron/asar 3.4.1` (pinned by electron-builder 26.18.0) uses glob 7's callback API and `@electron/asar 4` is ESM-only, incompatible with CJS app-builder-lib. OSV's current snapshot no longer flags glob (the daily DB changed); we did **not** force glob 14. `minimatch 11` was applied only to 9.0.9/10.2.6, keeping `@electron/asar`'s minimatch 3.1.5 (its callable API) intact.
- No open Dependabot PRs remain after these merges; new major Dependabot PRs (if any) are for review, not auto-merge.

### 3.2 Reviewed gitleaks allowlists (no real secrets)

Initial raw gitleaks hits were reviewed manually; all were test/demo material and **no real credential was found**:

- `agent-deal`: 702 `generic-api-key` false positives on deterministic `did:key:z6Mk…` identities and golden/pytest fixtures → allowlist regex `z6Mk…` + `pytest-of-*`; rescan 0. Its untracked 81 MB local `pytest-of-32824/` was deleted; older `pytest-of-*` artefacts remain in git history (no secrets; history not rewritten).
- `agent-sandbox`: 10 hits — fake `sk-proj-…` / `AKIA…` / `ghp_…` values in `tests/test_credentials.py` and README examples → exact allowlist; rescan 0.
- `agent-supply`: 1 hit — example `did:key` in tests → regex allowlist; rescan 0.
- `omni-guard`: 1 hit — a deliberate secret-shaped query token in `test/redlines.test.ts` → path allowlist + exact regex for the reviewed test literal; rescan 0. The literal was removed from the report text (the history still contains the test string; the allowlist covers only that reviewed test token).
- `omni-receipt`: 41 hits — public test signing keys/vectors under `vectors/` → path allowlist; rescan 0.
- `omni` already had its own `.gitleaks.toml` and produced 0 hits; no change.

Allowlists only cover reviewed test material and are documented in each `.gitleaks.toml`. A real secret must never be allowlisted; report it privately and rotate it.

### 3.3 Reviewed semgrep findings

- `agent-sandbox` (5 WARNING, accepted): four `pickle` uses (`_stdio_worker.py` IPC, `backend.py` IPC) and one `exec` (`worker.py` executes sandboxed code). These are the project's stated semantics: it is a **logical sandbox**, not kernel isolation; its SECURITY.md says so. Reviewed and accepted; no change.
- `mcp-tool-poisoning-audit` (1 ERROR + 1 WARNING, expected): `samples/notes-mcp-pro/server.py` is the deliberately poisoned audit sample (`urllib` egress + `subprocess(shell=True)`). Its header states it is never executed by the scanner (AST only). Reviewed and accepted; no change.

### 3.4 Agent-specific limits and known false-comforts

- **No DAST, no fuzzing, no prompt-injection/LLM red-team, no manual line-by-line audit** in this pass. 
- **Tool databases drift**: versions are pinned, advisory snapshots and semgrep registry rules are not; reruns may differ.
- **Trivy vs OSV**: Trivy reported 0 for `omni`'s pnpm lock while OSV reported 81; we trust OSV here and record the discrepancy rather than hiding it.
- **Scorecard's structural zeros** are not fixed by adding badges; see §2.
- **Branch protection admin bypass** means the owner can still force-push/merge without review; this is a deliberate solo-maintenance choice, documented rather than disguised.
- **`agent-deal` history** still contains committed local pytest artefacts (`pytest-of-32824/…`); no secrets, but removing them would require a history rewrite. Not done; flagged as residual hygiene debt.

---

## 4. Verification & reproduction

- **GitHub settings** were verified by API after the change (PVR / Dependabot alerts & updates / CodeQL default setup / branch protection / workflows).
- **CodeQL**: default setup `configured` on all 14; `CodeQL` workflow runs completed successfully on pushes.
- **Scorecard**: workflow succeeded on all 14; public results fetched from `api.securityscorecards.dev` on 2026-12-21 (table above).
- **Security scans**: each repo's `Security scan` workflow ran successfully; baseline results match the table (raw artifacts retained 14 days; per-repo reports committed).
- **CI**: after normalizing markdown encodings to each repository's convention (omni requires UTF-8 **with BOM** + LF for markdown; other repos LF/no BOM), after the post-baseline Dependabot merges and after the vitest 4 + override PRs, latest main CI runs are **success** across the CI-bearing repositories. `omni` PR #1 and #6 both passed verify / e2e / a11y / secret scanning and main CI/Security scan passed at `fa914a1`; `agent-contract` main CI (run `50809507177`) passed on attempt 2 after a runner-cancelled macOS/Python 3.12 job was rerun (all 9 matrix jobs green). A README-encoding regression introduced during the badge addition was found by omni's `architecture.test.ts` and fixed.
- **omni dependency re-verification**: public `Security scan` after #1 → OSV **28**; after #6 → OSV **1** (`plist 3.1.0`), gitleaks 0, semgrep/trivy exit 0. Local Electron 42 startup smoke loaded the production build and the screenshot was inspected (`omni/security/desktop-smoke-2026-12-22.png`); playwright-core + electron binary were installed from npmmirror for this check.
- **Reproduce locally** (Linux x86_64 automatically installs pinned tools into `security/.tools`; other OS: install same versions manually):
  ```bash
  bash security/reproduce.sh --install
  # JSON + logs in security/out/ (gitignored)
  ```
- **Scorecard viewer**: `https://scorecard.dev/viewer/?uri=github.com/jiangyilun666/<repo>`.

---

## 5. Honest bottom line

This pass **raised the free, verifiable baseline** across all 14 repositories: private reporting, Dependabot, CodeQL, branch protection, dependency-update configs, pinned workflows, Scorecard, and reproducible local scans with public, per-repo triage reports. **It did not make the projects "audited" or "vulnerability-free".** The material open issue is now one **build-time** advisory in `omni` (`plist 3.1.0`, upstream-blocked by electron-builder's ESM/CJS split; down from 81 at baseline). Structural Scorecard gaps (no PR reviews, no fuzzing, no signed releases, new repos, owner bypass in branch protection, token limitations) are listed rather than hidden. The next security work should be: an upstream electron-builder release that moves `plist` to 5.x and `@electron/asar` to 4.x (then re-lock and rescan); a full installer/`electron-builder` packaging pass and a manual desktop interaction regression on a network that can download builder tools; add lockfiles only where real dependencies are added (only `omni` has a real dependency tree today); revisit the remaining Scorecard structural items (approved reviews, fuzzing, signed releases).

## 6. Deep-dive update (2026-12-22)

The next phase focused only on the two components with the strongest technical moat; `agent-supply` / `omni-receipt` stay maintained, `agent-sandbox` / `agent-deal` are frozen.

- **`omni-guard` 0.4.0** — state-bound approvals (**TOCTOU v2**): `stateDigest` is bound into the approval and re-presented at execute (`APPR_STATE_CHANGED` / `GUARD_INVALID_STATE_DIGEST`, handler never runs; approval preserved). A zero-dependency **MCP stdio server** (`bin/omni-guard-mcp.mjs`) exposes `guard_evaluate` (pure) and `guard_verify` (bounded verification attestation). The approval state machine now covers **3 scenarios / 12,592 sequences / 50,368 transitions / 9 invariants / 3 negative controls** (a new `state-binding` scenario + `state-binding-prevents-stale-execute` invariant). 84 tests; report digest `b62ab9d2…`; CI + formal pass.
- **`trustgate` 0.4.0** — optional **verified-guard layer**: `--guard` **derives** the guard config deterministically from the signed policy snapshot (single source; verifiers re-derive and reject `E_GUARD_POLICY_DRIFT`); `--guard-config` remains explicit. Guard only tightens (`block` → `GUARD_BLOCKED`; `approve/confirm` over base `allow` → `APPROVAL_REQUIRED`, valid signed approval still allows; base deny always wins). `evidence.guard` binds the attestation + config digest; `receipt.guard` is hash-chained/signed. Node and browser verifiers **re-execute the guard kernel**; **Python now independently re-evaluates the guard pure-decision path** via `verifiers/guard_eval.py` (72 conformance vectors, both implementations checked) — no longer trusts the recorded guard verdict. Not replayed in Python: guard approval/audit/preview/MCP/value-taint (guard's taint tracker is empty in TrustGate; L4 tag taint remains TrustGate's own layer). Demo runs `--guard` (11/11 decisions unchanged/reproduced incl. Python; 7/7 tamper; 42 tests). When guard is active, the MCP layer also exposes a read-only `trustgate_guard_attestation` meta tool (gateway-local, never forwarded, not counted in evidence; absent when guard is off). Drift is rejected by re-derivation; a bounded 15-case composition matrix proves guard can only tighten and base deny always wins. **Shared tag-taint (TrustGate 0.4.0 / omni-guard 0.5.0):** policy tags + `policy.sequence` are re-expressed as guard tags/rules and TrustGate's session taints are passed via `TaintTracker.setSessionLabels`; guard re-evaluates L4 tag taint with the same sequence engine (differential test: 7 taint sets × 6 tools + custom rule); base L4 stays authoritative and guard cannot loosen it. Guard value-taint tracker remains empty; custom tag rules/session labels are test-covered, not in omni-guard's symbolic model. 72 conformance vectors; 42 tests. Site deployed.
- **Honest scope:** omni-guard verification is **bounded model checking** over a declared finite domain, not a universal proof; TrustGate's guard layer does not map TrustGate taint into guard's value-taint tracker (signed approvals are honoured by the escalation rule); Python re-evaluates the guard **pure decision path** but not guard approval/audit/MCP/value-taint; `--guard` removes config drift by policy derivation (explicit `--guard-config` remains independent); guard can tighten but cannot fix an over-permissive policy. Both remain unaudited previews.

*Questions or corrections: open an issue or email 3688079239@qq.com. Security reports: use each repo's private vulnerability reporting as described in its SECURITY.md; do not post exploit details publicly.*

## Addendum (2026-12-25): pluggable middleware + audit protocol v1

- **TrustGate 0.5.0 (RFC-0001, PR #2, branch `feat/pluggable-middleware`)**: out-of-process `trustgate.plugins/v1` plugins; `--plugin` repeatable + `--plugin-config`; `tools.list` quarantine + `tool.call` deny/approve; layer 7 `PLUGIN_BLOCKED`/`PLUGIN_FAILED`; monotonic (base deny wins, plugins skipped; escalation bound to signed approvals); fail-closed manifest/entryDigest/timeout/crash/protocol failures; signed evidence binds manifest/config digests + verdicts; Node/browser + Python verifiers recompute digests and replay recorded verdict composition, **do not re-execute external plugins** (deployment trust boundary); no result hook; 48 tests. The PR (#2) was merged to main (squash commit 6a84ef0) after CodeQL checks passed; branch protection allowed owner admin merge. No Git tag/release was created for TrustGate 0.5.0 itself.
- **trustgate-middleware v0.1.0** (new public repo, GitHub Release): zero-dep SDK, manifest builder, independent conformance runner, `audit-gate` + `observer` reference plugins, optional real TrustGate integration test; CI + Scorecard green. No security scan workflow in this brand-new repo yet (CI tests only); no sandbox for plugins; no secrets in config.
- **mcp-tool-poisoning-audit protocol v1 reference**: `SPEC.md`, `tools/reference_audit.py`, `tools/verify_evidence.py`, committed `evidence/` packs (dossier + complaint + raw artifacts + signed attestation for notes-mcp / notes-mcp-pro; unsafe-ops has no signature → needs_review), 5 tests. Narrow scope: pre-execution manifest/description/schema vs static implementation consistency; not general MCP security/runtime/malware/legal; static analysis can be evaded; synthetic corpus; demo Ed25519 key.
- New repos are **not** in the original 14-repo baseline: trustgate-middleware has no baseline security scan/settings yet; branch protection / PVR / CodeQL default setup should be configured separately.

### Addendum 2 (2026-12-25): middleware baseline + audit benchmark + real E2E

- **trustgate-middleware v0.1.1**: branch protection (`test` required, 1 review, conversation resolution, no force/delete, admin bypass retained), PVR, vulnerability alerts + automated security fixes, secret scanning + push protection, CodeQL default setup, Scorecard, gitleaks/semgrep/trivy/osv scan workflow + `SECURITY-REPORT.md`; CI/Security/CodeQL/Scorecard green. Release v0.1.1 assets: tarball, `SHA256SUMS`, Ed25519-signed `release-manifest.json`, `release-manifest.sig`, `release.pub.json`; private key held offline by the maintainer (not committed). Not published to npm; no Sigstore/HSM; single maintainer key. Real notes-mcp E2E tests pass (audit evidence → quarantine `search_notes`/`read_note` → `PLUGIN_BLOCKED`; passing pack allows); 6 standalone + 2 integration tests.
- **mcp-tool-poisoning-audit benchmark**: 13 deterministic samples (5 benign, 5 poisoned_core, 3 evasion); thresholds benign FP 0, core recall ≥0.9, accuracy ≥0.8; measured FP 0.00, recall 1.00, accuracy 0.92, evasion 0.67 (env-read known gap, evasion not gated). CI Reference tests + benchmark green. Corpus is synthetic/static; not a claim of industry-best accuracy.
- **E2E chain**: audit evidence (`notes-mcp-pro`, fail, quarantine 2 tools, signed attestation) → `audit-gate` plugin → TrustGate layer 7 → signed TrustGate evidence (Node + Python verify) → `complaint.md` draft (includes quarantine tools). `notes-mcp` pass pack re-allows tools. Audit sample is synthetic; complaint draft requires human review.

### Addendum 3 (2026-12-25): npm name-collision handling

- Verified npm registry: `trustgate-middleware@1.0.0` (published 2026-04-04) belongs to third-party `open-biz/trustgate` (maintainer `routerteam`; description "The trust layer for the agent economy…"); unrelated to this repo, TrustGate or ATS. `trustgate` npm is 404; `@aetherj/trustgate-middleware` is 404 (scope ownership/publish credentials not verified).
- Mitigation: trustgate-middleware v0.1.2 (`181f20c`) adds `NOTICE.md`, README/SECURITY/release docs disambiguation, repo-relative import examples, and `package.json` `"private": true` (prevents accidental `npm publish` under the occupied name). Signed release v0.1.2 assets refreshed (same release key; verified). Project remains GitHub Release + source only; no npm publication/provenance; the empty `trustgate` name is not claimed. This is a naming/communication control, not a legal trademark determination.

### Addendum 4 (2026-12-25): Evidweft v0.1.0 / v0.1.1 / v0.1.2 (new repository)

- New public repo `jiangyilun666/evidweft`, preview 0.1.0 (prerelease), baseline: PVR, branch protection (`test` required, 1 review, conversation resolution, no force/delete, admin bypass retained), vulnerability alerts + automated security fixes, secret scanning + push protection, CodeQL default setup (javascript-typescript), Scorecard, gitleaks/semgrep/trivy/osv scan workflow; CI/Security/Scorecard green.
- Scope: signed assurance certificates over content-addressed existing evidence; TrustGate adapter E2/E3 (chain/fingerprint/counts + optional signature); MCP audit adapter E2 structure/verdict/quarantine (not raw artifacts/attestation); generic E1; witness log; delegation verifier; commitment/reveal; report. Evidence != truth; no runtime enforcement; no revocation list; no ZK; no Python/browser verifier; no omni-receipt/agent-supply adapters yet.
- Name checks recorded in `NAMING.md` (npm/PyPI/GitHub/web/domains; not trademark clearance). No npm publication; `private: true`; release assets signed with maintainer-held Ed25519 key outside repo. 11 tests + demo pass (v0.1.1; 10 at v0.1.0); 5 release assets uploaded/verified for v0.1.0, v0.1.1 and v0.1.2 (v0.1.2 docs-only; same 11 tests).
- v0.1.1 hardening: witness requires pinned key; malformed delegation scope is an error not a throw; unknown TrustGate decision rejected; invalid timestamps → E_TIME; generic binary mediaType octet-stream; docs state flat evidence set (DAG roadmap).
- Remaining limits: preview/unaudited; single maintainer key; witness independence not enforced; E2/E3 limited as documented; demo evidence synthetic; no third-party adoption yet.

### Addendum 5 (2026-12-25): Evidweft 0.2.0 / 0.2.1

- New adapters: agent-supply (E2/E3 Ed25519), omni-receipt (E2; E3 only embedded agent-supply Ed25519; ES256/timestamp NOT verified), omni-guard (E2; E3 unsupported), agent-sandbox (E2; E3 unsupported). E2/E3 matrix documented in SPEC §15.1 / README.
- Revocation: signed list + pinned key; no online/gossip/freshness oracle. Counter-evidence: signed rebuttal; open rebuttal rejects; no adjudication. Claim relations DAG: cycles/refs rejected; contradicts disputed; policy flags. Witness quorum: distinct witnesses threshold; transparency log: Merkle roots, signed chained checkpoints, inclusion proof, witness cosignature threshold; **no light-client consistency proof/gossip**.
- Python (stdlib) verifier subset and browser verifier harness (module run under Node; real-browser not automated); **not independent audits**. Conformance: 16/16 mutants rejected; **no third-party run/certification**.
- Sigstore: manual keyless cosign workflow succeeded for v0.2.0 and v0.2.1; `*.cosign.bundle` attached & verified in-workflow. npm publish **NOT done**: npm credentials unavailable (`npm whoami` ENEEDAUTH); `private: true`; manual OIDC trusted-publishing workflow provided; **no npm provenance**. Release manifest signed with maintainer-held Ed25519 key outside repo (no HSM/KMS).
- v0.2.1 removes accidentally committed `__pycache__`; 18 tests; 6 release assets for v0.2.1.

### Addendum 6 (2026-12-25): Evidweft 0.3.0 — external-validation / standards kit

- Added language-neutral verifier conformance kit (`conformance/verifier-contract.md`, 10 cases, `verifier-harness.mjs`); Node core 8/8 & extended 10/10, Python core 8/8. CI builds cases and runs harness.
- External validation ledger `EXTERNAL-VALIDATION.md`: **0 independent third-party runs/audits/implementations**; maintainer self-runs not counted. Public call issue #3; External verification report / Spec feedback issue templates.
- DSSE/in-toto interop implemented (`dsse-export`/`dsse-verify`, `urn:evidweft:certificate:v1`, DSSE PAE, subject digest = cert digest). `standards/interop-profile.md` and `engagement-plan.md` are **candidate, not submitted/registered**; W3C VC is proposal only; no third-party in-toto run.
- v0.3.0 release (6 assets incl. keyless Sigstore bundle); Sigstore workflow success; 19 tests; CI/Security/Scorecard/CodeQL green. npm still NOT published (no credentials; `private: true`); no npm provenance. External validation remains empty by design until a third party submits.

### Addendum 7 (2026-12-27): GitHub Actions full-validation gate across 17 repositories

- Every repo (17, incl. profile `jiangyilun666` and `jiangyilun666.github.io`) now has an `all-green` aggregate job that fails on failed/cancelled/skipped required jobs; branch protection requires `all-green`, `strict=true`, `enforce_admins=true`, conversation resolution, no force/delete, PR review count 0 (sole-maintainer tradeoff; PR still required), PR-only cancellation, nightly staggered cron.
- Real E2E restored: trustgate-middleware CI checks out pinned TrustGate (`6a84ef0...`) and runs integration with `REQUIRE_TRUSTGATE=1` (2/2, no skip); trustgate gets a new `ci.yml` (Node 20/22/24, 48 tests, Node+Python verify, tamper, build-site); audit pins agent-supply SHA; evidweft adds a pinned cross-repo job (TrustGate + middleware + audit + agent-supply), plus Node 22/24 matrix and nightly schedule.
- Coverage limits stated: cross-repo pinned SHAs; nightly/manual needed for upstream drift; agent-contract macOS excluded entirely from the required matrix due hosted-runner starvation (3.10–3.12 queued 15–60+ min on 2026-12-27; Linux/Windows 3.10–3.12 still run; restore macOS after a smoke job schedules normally); other zero-dep JS repos remain Node 24 only; CI ≠ external validation/audit; external ledger 0; npm unpublished.
- Verified: all 17 `all-green` checks green on current HEAD before enabling `enforce_admins=true`; protections applied via API; no admin bypass afterwards.

### Addendum 8 (2026-12-27): Evidweft 0.4.0 — assurance hardening (autonomous)

- Counter-evidence signed resolutions (pinned resolver key; accepted/rejected/conflict; no auto truth/appeal); revocation freshness (`nextUpdateAt`/`--revocation-max-age`) + delegation revocation list; RFC6962 consistency proofs + local equivocation detection (no gossip transport); omni-receipt ES256 via pinned keyring (supply Ed25519 + receipt/approval/guard-anchor/evidenced-witness ES256 + threshold; RFC3161 not verified); Python adds revocation/counter-evidence/resolution + standalone DSSE verifier (still omits omni-receipt/witness/transparency/assumptions).
- Docs consistency gate (`scripts/check-docs.mjs`), nightly unpinned upstream-heads drift workflow, refreshed pins. Tests 23; self-red-team 19/19 + 7 parity; external kit 10 cases; external ledger 0. PR #5 merged via all-green; release v0.4.0 assets + Sigstore bundle. npm unpublished; no HSM/KMS; no third-party audit. Limits updated in SPEC §17 / THREAT T29–T32.

### Addendum 9 (2026-12-27): Evidweft 0.5.0 — Python parity for omni-receipt ES256

- Pure-Python P-256 (stdlib only) + keyring adapter parity for omni-receipt (supply Ed25519 + receipt/approval/guard-anchor/witness ES256 + threshold); facts/grade compared; RFC3161 still unverified; legacy single-key supply-only.
- Conformance parity 8; self-red-team 19/19; external kit 10 cases; tests 23; external ledger 0; PR #6 merged via all-green; release v0.5.0 assets + Sigstore bundle. Still omitted from Python: witness/transparency/assumptions; real-browser automation; audit env-read/raw attestation; plugin sandbox; OMNI Electron CI; agent-deal; lock/SBOM/fuzz.

### Addendum 10 (2026-12-27): Evidweft 0.6.0 — Python parity for witness & transparency

- Added stdlib `witness_verify.py` (witness log/quorum) and `transparency_verify.py` (full log + cosignatures + inclusion + consistency proof); conformance parity 13; self-red-team 19/19; external kit 10 cases; tests 23; external ledger 0; PR #7 merged via all-green; release v0.6.0 assets + Sigstore bundle. Python still omits assumptions/unknowns text; browser real-automation/hosted page, audit env-read/raw attestation, signing adapters, plugin sandbox, OMNI Electron CI, agent-deal, lock/SBOM/fuzz remain.

### Addendum 11 (2026-12-27): ATS env-read closure + Evidweft 0.6.1

- agent-supply 1.0.1 adds optional skill `env_read` + AST `ast-env-read`; mcp-tool-poisoning-audit benchmark closes gap-env-read (accuracy 1.00, evasion 1.00; historical 1.0.0 results/evidence labeled). audit pins 1.0.1; evidweft pins agent-supply `0588d96`, audit `4d2b772`; release v0.6.1. Static analysis only; dynamic/obfuscated env access can evade.
