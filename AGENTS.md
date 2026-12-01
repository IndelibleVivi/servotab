# Servotab — Repo Contract

## Product Identity & Package Topology

- **Identity:** `servotab` (`https://servotab.com`) — a quiet, risk-scaled Codex engineering method layer (*“Method as exponent, not machinery.”*). Servotab is independent and community-maintained; never claim it is an official OpenAI product or published in the OpenAI plugin directory without matching observed evidence.
- **Topology:** Exactly 1 implicit-eligible router (`servotab`) and 12 explicit-only leaves (`design`, `spec-chain`, `plan`, `execute`, `debug`, `tdd`, `review`, `incorporate`, `verify`, `worktree`, `delegate`, `finish`). Maintain both the plugin layout (`plugins/servotab/`) and the single-skill layout (`plugins/servotab/skills/servotab/`) from the canonical source.
- **Retired surfaces:** `brainstorm`, `receive-review`, `review-feedback`, and `parallel` are retired IDs (retain only in historical changelogs/migration notes; never restore as active skills/references). Root `skills/`, `install.sh`, `uninstall.sh`, `scripts/install.py`, and `scripts/uninstall.py` are retired — `scripts/build_skills.py` fails closed if root `skills/` exists and must never recursively delete untracked/unknown files there.

## Truth Ownership & Generated Surfaces

| Surface | Authority / Rule |
| --- | --- |
| `methods/*.md`, `scripts/skill_catalog.py`, `scripts/build_skills.py` | Canonical method bodies, skill IDs/metadata, and generator |
| `assets/` (`servotab-mark-ink*`, `skill-icons/*`) | Canonical identity assets (keep `LICENSE` / `NOTICE.md` / `LICENSING.md` path map exact) |
| `plugins/servotab/{skills,assets}/**`, `PACK_MANIFEST.json`, `plugins/servotab/.codex-plugin/plugin.json` | **Generated projections — never hand-edit.** Regenerate via `build_skills.py` & `generate_pack_manifest.py`. |
| `plugins/servotab/plugin.json`, `.agents/plugins/marketplace.json` | Portable plugin contract & marketplace route |
| `site/` | Static public website (Methods catalog imports root `assets/skill-icons/*`) |
| `README.md`, `README.zh-CN.md` | Factual parity across English canonical & Chinese reader editions |
| `docs/current-state.md`, `docs/specs/`, `docs/plans/` | Volatile release/deployment state; specs (`outcome`) and task plans (`route`, single coordinator-maintained entry) |

## Hard Engineering & Release Boundaries

- **Skill SVG requirement:** Every shipped skill SVG must declare a **`viewBox` of at least 48 × 48 px** (the OpenAI upload scanner reads size from `viewBox`), with any explicit `width`/`height` also ≥ 48 × 48 px.
- **Editing workflow:** Edit `methods/*.md`, `scripts/skill_catalog.py`, or `assets/` -> run `python3 scripts/build_skills.py` -> regenerate `PACK_MANIFEST.json` after validation passes -> inspect canonical + generated diffs together.
- **Legacy migration (`scripts/migrate_legacy_install.py`):** Default is read-only; never run `--retire --dest <root>` while `docs/current-state.md` records a migration hold, and state target + reason before mutating live installed files (`docs/migration-from-softpowers.md`).
- **Website & release boundaries:** Keep `site/src/config.ts` source version distinct from observed published release; keep `SITE.methodContractsRef` pointing to a pushed revision containing advertised contracts. Domain redirects belong in Cloudflare account config (never `site/public/_redirects`), and Git-connected vs direct-upload Pages topologies must not be swapped silently.
- **External gates & privacy:** GitHub rename/visibility, tags/releases (`scripts/build_release.py` on clean commit; receipts outside tree), Cloudflare deploy/DNS, and OpenAI directory submission remain separate explicit gates. Keep private Faye/Cove continuity, raw traces, tokens, and personal paths outside the public repo.

## Verification

Deterministic source/package gate (Python 3.10+ + `requirements-dev.txt`):
```bash
python3 scripts/build_skills.py --check
python3 scripts/validate_sync.py
uv run --with-requirements requirements-dev.txt python3 scripts/validate.py plugins/servotab/skills
uv run --with-requirements requirements-dev.txt python3 scripts/generate_pack_manifest.py --check
uv run --with-requirements requirements-dev.txt python3 scripts/selftest.py
uv run --with-requirements requirements-dev.txt python3 -m unittest discover -s scripts -p 'test_*.py' -q
python3 scripts/audit_public_tree.py
python3 -m py_compile scripts/*.py
```
- Website changes (`cd site`): `npm ci && npm test && npm run build` + desktop/mobile visual & interaction checks.
- Optional Field Lab no-target-model checks: `fieldlab {validate,selftest,list} fieldlab-pack.json` (never run live model attempts without explicit plan & budget).
