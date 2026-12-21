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

Scores below are the public **OpenSSF Scorecard** results (18 checks) as returned by `https://api.securityscorecards.dev` on 2026-12-21. Badges in each README point to the same data.

| Repository | Score | SAST | Branch-Protection | Security-Policy | Pinned-Deps | Vulnerabilities |
| --- | --- | --- | --- | --- | --- | --- |
| [agent-contract](https://github.com/jiangyilun666/agent-contract) | 6.0 | 0 | -1 | 10 | 4 | 10 |
| [agent-deal](https://github.com/jiangyilun666/agent-deal) | 5.9 | 0 | -1 | 10 | 3 | 10 |
| [agent-sandbox](https://github.com/jiangyilun666/agent-sandbox) | 6.1 | 0 | -1 | 10 | 5 | 10 |
| [agent-supply](https://github.com/jiangyilun666/agent-supply) | 5.8 | 0 | -1 | 10 | 5 | **7** |
| [omni](https://github.com/jiangyilun666/omni) | **5.3** | 0 | -1 | 10 | 7 | **0** |
| [omni-guard](https://github.com/jiangyilun666/omni-guard) | 6.4 | 0 | -1 | 10 | 10 | 10 |
| [omni-receipt](https://github.com/jiangyilun666/omni-receipt) | 6.4 | 0 | -1 | 10 | 10 | 10 |
| [omni-trust](https://github.com/jiangyilun666/omni-trust) | 6.4 | 0 | -1 | 10 | 10 | 10 |
| [omni-model-sign](https://github.com/jiangyilun666/omni-model-sign) | 6.4 | 0 | -1 | 10 | 10 | 10 |
| [omni-connector-contract](https://github.com/jiangyilun666/omni-connector-contract) | 6.4 | 0 | -1 | 10 | 10 | 10 |
| [omni-evidence-demo](https://github.com/jiangyilun666/omni-evidence-demo) | 6.4 | 0 | -1 | 10 | 10 | 10 |
| [trustgate](https://github.com/jiangyilun666/trustgate) | 6.4 | 0 | -1 | 10 | 10 | 10 |
| [mcp-tool-poisoning-audit](https://github.com/jiangyilun666/mcp-tool-poisoning-audit) | 6.4 | 0 | -1 | 10 | 10 | 10 |
| [jiangyilun666.github.io](https://github.com/jiangyilun666/jiangyilun666.github.io) | 6.1 | 0 | -1 | 10 | 10 | 10 |

**Do not read a 6.4 as "mostly secure" or a 0 as "no controls".** The low/inconclusive checks are structural and explained:

- **Branch-Protection `-1` (inconclusive)**: Scorecard's action token cannot read legacy branch protection for these repositories (`internal error: some github tokens can...`). Branch protection **is enabled** on all 14 (verified via GitHub API; see §1). The `-1` is a Scorecard measurement limitation, not absence of protection; we did not add a broad PAT to the public workflow to make the number look better.
- **SAST `0`**: CodeQL default setup is configured and analyses complete successfully on every repository (workflow `CodeQL`), but Scorecard's SAST check reports `no SAST tool detected` / `no pull requests merged` for this configuration. We did not disable default setup to install a custom workflow just to satisfy the check; CodeQL is running. This remains a Scorecard measurement gap.
- **Security-Policy**: 10/10 on all repos (PVR + SECURITY.md + fallback email). 
- **Pinned-Dependencies**: 10/10 where the only dependencies are pinned Actions; lower on repos whose CI runs `pip install`/`npm install` commands that are not hash-pinned (the Actions themselves are pinned to SHAs). Hash-pinning every Python/npm install is a separate supply-chain project; not done here.
- **Vulnerabilities `0` on `omni`**: Scorecard's OSV snapshot finds open advisories in `omni`'s `pnpm-lock.yaml` (see §3). "0" here is the Scorecard *check score* (0 = many vulnerabilities), not "zero vulnerabilities". 
- **Vulnerabilities `7` on `agent-supply`**: flags `examples/requirements/insecure-requirements.txt`, a deliberately insecure example fixture (see §3).
- **Maintained 0 / Contributors 0 / Code-Review 0 / Fuzzing 0 / CII-Best-Practices 0 / Signed-Releases -1 / CI-Tests -1 / Packaging -1**: these repos are young (<90 days), solo-maintained, with no merged PRs, no signed releases, no fuzzing campaign, and no CII badge. We did not manufacture these; they are real open work.
- The scores **improved** from the pre-hardening run (e.g. omni 4.2→5.3, omni-* 5.3→6.4, trustgate 5.6→6.4) through PVR, CodeQL, SECURITY.md, dependabot.yml, pinned Actions, and branch protection. We report both the improvement and the remaining ceilings.

---

## 3. Local scan results (5 tools)

**Toolchain (pinned):** semgrep 1.190.0 (`p/security-audit`), gitleaks 8.30.1 (full git history + working tree, redacted), trivy 0.77.0 (vuln + misconfig; secrets left to gitleaks), osv-scanner 2.8.0, pip-audit 2.10.1 (isolated venv). Every repository has `security/reproduce.sh`; CI runs the same script (`Security scan`) weekly/on push; artifacts kept 14 days. Install script verifies SHA-256 of downloaded binaries.

| Repository | semgrep | gitleaks (after triage) | trivy | osv-scanner | pip-audit | Open items |
| --- | --- | --- | --- | --- | --- | --- |
| agent-contract | 0 | 0 | 0 | N/A (no lockfile) | 0 | — |
| agent-deal | 0 | 0 (raw 702, all DIDs/fixtures) | 0 | N/A | 0 | history contains old `pytest-of-*` artefacts (no secrets; not rewritten) |
| agent-sandbox | 5 warnings (reviewed) | 0 (raw 10, test tokens) | 0 | N/A | 0 | semgrep warnings accepted by design |
| agent-supply | 0 | 0 (raw 1, test DID) | 0 | 6 / 2 pkgs in intentional insecure fixture | 0 | deliberate example fixture only |
| omni | 0 | 0 | 0 | **81 / 10 pkgs — open** | N/A | **open dependency debt** (see below) |
| omni-guard | 0 | 0 (raw 1, test fixture) | 0 | N/A | N/A | — |
| omni-receipt | 0 | 0 (raw 41, public test vectors) | 0 | N/A | N/A | — |
| omni-trust | 0 | 0 | 0 | N/A | N/A | — |
| omni-model-sign | 0 | 0 | 0 | N/A | N/A | — |
| omni-connector-contract | 0 | 0 | 0 | N/A | N/A | — |
| omni-evidence-demo | 0 | 0 | 0 | N/A | N/A | — |
| trustgate | 0 | 0 | 0 | N/A | N/A | — |
| mcp-tool-poisoning-audit | 2 (deliberate poisoned sample) | 0 | 0 | N/A | N/A | sample findings expected |
| jiangyilun666.github.io | 0 | 0 | 0 | N/A | N/A | — |

"N/A (no lockfile)" is not a clean bill of health: only `omni` has a committed lockfile; Python repositories have only `pyproject.toml` (pip-audit audits the resolved install), and several JS repositories have no lockfile, so OSV/Trivy find no package source. Adding lockfiles is recommended follow-up.

### 3.1 `omni` — the one material open dependency finding

OSV-Scanner reports **81 advisories across 10 packages** in `pnpm-lock.yaml` (OpenSSF's independent snapshot shows 78; both are open debt):

- `electron` 33.4.11 — 46 advisories
- `tar` 7.5.24 — 22
- `extract-zip` 2.0.1 — 2
- `minimatch` (two versions) — 2 each
- `tinypool` 1.1.1 — 2
- `@vitest/mocker` 3.2.7 — 2
- `glob` 7.2.3, `semver` 7.7.4, `vitest` 3.2.7 — 1 each

These are predominantly dev/build/test dependencies (Electron packaging, Vitest), but OMNI is a desktop app that ships Electron; this is real debt, not a false positive. Dependabot opened PRs: **#2 electron 33→42** (CI passed), **#1 vitest 3→4** (CI failed), **#4 npm group (7 updates)** (CI failed). **None of the major upgrades was auto-merged**; they require maintainer review and a real app regression pass. This remains the top open security task for the next cycle. `electron`/`tar` upgrades should be evaluated together, then the lock regenerated and scans re-run.

### 3.2 Reviewed gitleaks allowlists (no real secrets)

Initial raw gitleaks hits were reviewed manually; all were test/demo material and **no real credential was found**:

- `agent-deal`: 702 `generic-api-key` false positives on deterministic `did:key:z6Mk…` identities and golden/pytest fixtures → allowlist regex `z6Mk…` + `pytest-of-*`; rescan 0. Its untracked 81 MB local `pytest-of-32824/` was deleted; older `pytest-of-*` artefacts remain in git history (no secrets; history not rewritten).
- `agent-sandbox`: 10 hits — fake `sk-proj-…` / `AKIA…` / `ghp_…` values in `tests/test_credentials.py` and README examples → exact allowlist; rescan 0.
- `agent-supply`: 1 hit — example `did:key` in tests → regex allowlist; rescan 0.
- `omni-guard`: 1 hit — deliberate `?token=abcdef123456` in `test/redlines.test.ts` → path allowlist; rescan 0.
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
- **CI**: after normalizing markdown encodings to each repository's convention (omni requires UTF-8 **with BOM** + LF for markdown; other repos LF/no BOM), main-branch CI was re-run; see individual Actions pages for current status. A README-encoding regression introduced during the badge addition was found by omni's `architecture.test.ts` and fixed.
- **Reproduce locally** (Linux x86_64 automatically installs pinned tools into `security/.tools`; other OS: install same versions manually):
  ```bash
  bash security/reproduce.sh --install
  # JSON + logs in security/out/ (gitignored)
  ```
- **Scorecard viewer**: `https://scorecard.dev/viewer/?uri=github.com/jiangyilun666/<repo>`.

---

## 5. Honest bottom line

This pass **raised the free, verifiable baseline** across all 14 repositories: private reporting, Dependabot, CodeQL, branch protection, dependency-update configs, pinned workflows, Scorecard, and reproducible local scans with public, per-repo triage reports. **It did not make the projects "audited" or "vulnerability-free".** The material open issue is `omni`'s dev/Electron dependency debt (81 OSV advisories; Dependabot PRs open, not auto-merged). Structural Scorecard gaps (no PR reviews, no fuzzing, no signed releases, new repos, owner bypass in branch protection, token limitations) are listed rather than hidden. The next security work should be: evaluate/merge the Electron and Vitest upgrades with a real regression pass; add lockfiles to the Python/JS repos; then revisit the remaining Scorecard items.

*Questions or corrections: open an issue or email 3688079239@qq.com. Security reports: use each repo's private vulnerability reporting as described in its SECURITY.md; do not post exploit details publicly.*
