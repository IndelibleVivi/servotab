# Servotab for Codex

English | [简体中文](README.zh-CN.md)

[![Validate](https://github.com/IndelibleVivi/servotab/actions/workflows/validate.yml/badge.svg)](https://github.com/IndelibleVivi/servotab/actions/workflows/validate.yml)
[![License: layered](https://img.shields.io/badge/license-SUL--1.0%20%2B%20CC%20BY--NC--SA%204.0-blue.svg)](LICENSING.md)

Servotab is an independent, community-maintained engineering-method plugin for Codex. Clear changes stay direct. Stronger method appears only when risk, scope, or uncertainty warrants it. Fresh evidence closes the actual outcome.

> Method as exponent, not machinery.

Latest GitHub release: **[`0.7.0`](https://github.com/IndelibleVivi/servotab/releases/tag/v0.7.0)**, bringing Plan strategy, durable task continuity, comparative Design/Debug judgments and Incorporate into one release. The package remains one implicit router, twelve explicit leaves and 70 files, with no added runtime machinery. See the [0.7.0 release notes](docs/releases/0.7.0.md). The tagged release and its receipt establish exact source and package identity; they do not establish installation, website deployment, directory update, or improved live model behavior.

The owner-confirmed [OpenAI Plugins Directory listing](https://chatgpt.com/plugins/plugins_6a952d7c729c819196646fda7ec9ad94) publishes version `0.7.0`, developer `Yifei Fang`, and all thirteen Servotab skills, including `Incorporate` and `Worktree`. GitHub release tags and Directory publication remain separate states, and the listing exposes no package digest. See [current state](docs/current-state.md) for evidence and limits.

**Upgrade to 0.7.0:** change explicit `$review-feedback` calls and saved method-path references to `$incorporate`. No compatibility alias ships; technical review verification and shared-contract correction remain within Incorporate. Older tagged archives and the separately observed directory payload retain their published method sets.

**[0.7.1 release candidate](docs/releases/0.7.1.md)** covers engineering tasks outside Git, including local scripts, configuration, hooks, automation and services. For a request that mixes a small edit with an open decision, the router calls for progress on the edit while the decision is resolved. Specified references and feedback go to `incorporate`.

## What Servotab changes

Servotab keeps four stable promises:

- Clear changes stay direct.
- Risk brings stronger method.
- Fresh evidence closes the loop.
- The requested outcome stays whole.

Describe the engineering task in your own words. In the Codex plugin, `servotab` is the sole router eligible for implicit use. The twelve method leaves are explicit shortcuts. Your request, applicable instructions, and host permissions govern work, including Git and deployment decisions.

A log, screenshot, review, old plan, or generated artifact can contribute evidence, inspiration, and accepted requirements together. Its role follows the current request; it does not authorize itself or silently become the current specification.

The [Incorporate](methods/incorporate.md) method carries specified discussions, feedback, research, and references into appropriate effects on the target work. It covers important contributions before selecting implementation priorities, follows corrections in context, and preserves explicitly selected forms as well as their purpose. Open ideas can sharpen a design, example, or verification without automatically becoming features. When implementation is requested, the method carries adopted implications through the affected work and checks the result. Technical review retains its code-based verification within the same method. Bounded requests stay bounded, with no mandatory summary document, ledger, or new approval round.

Release `0.6.5` develops that same complete-outcome thesis at execution time. Cross-component plans identify an early path through the real entry point and material state boundary; execution connects and observes that path before multiplying peer features, preserving risk-appropriate red-green work and the full accepted scope; and a confirmed review correction follows the shared contract to affected consumers while protecting legitimate exceptions and explicit write limits. When several methods participate, the goal, plan, responsibility owner, evidence, and remaining scope stay continuous instead of restarting the commission. The new `feedback-correction-radius` canary separates visible regression checks from an independent complete-contract oracle and semantic review; these checks do not establish improved target-model behavior.

The pending `0.7.1` router asks for relevant external references or current documentation before a substantial product, interaction, visual, architecture, or implementation choice hardens. Clear changes stay direct, and Soundings can help when available without becoming a dependency.

## Install

Open the [official Servotab listing](https://chatgpt.com/plugins/plugins_6a952d7c729c819196646fda7ec9ad94) in ChatGPT to add the publicly available plugin.

For source inspection or maintainer testing, install the tagged 0.7.0 package from a public checkout:

```bash
git clone --branch v0.7.0 --depth 1 https://github.com/IndelibleVivi/servotab.git
cd servotab
codex plugin marketplace add .
codex plugin add servotab@personal
```

The repository marketplace is named `personal`; it resolves `servotab@personal` to the generated plugin package under `plugins/servotab/`.

Open a fresh Codex task or process after installation so skill discovery is rebuilt. Confirm the installed and enabled package with:

```bash
codex plugin list --marketplace personal
```

For a checkout whose `VERSION` is `0.7.0`, the receipt should contain:

```text
servotab@personal  installed, enabled  0.7.0
```

For a machine-readable discovery check on a system with `jq` and `rg`:

```bash
codex debug prompt-input "Check Servotab discovery." \
  | jq -r '.[].content[]?.text // empty' \
  | rg 'servotab:servotab'
```

The command must return a skill entry named `servotab:servotab` from the installed plugin cache.

### Tested compatibility receipt

On 2026-08-31, the `0.4.0-rc1` source-checkout marketplace route, installed/enabled package receipt, and fresh-process router discovery were verified on macOS with `codex-cli 0.147.0`. On 2026-09-05, the current maintainer machine installed the `0.6.0` source candidate with an exact 69-file source/cache match and observed `servotab:servotab` in fresh-process prompt input. On 2026-09-06, that machine refreshed `servotab@personal` from the clean 0.6.1 release source and verified installed/enabled version 0.6.1, an exact 69-file source/cache match with no symlinks, and fresh-process `servotab:servotab` discovery. These are bounded compatibility and discovery receipts for the named payloads on the inspected machine; they are not a guessed minimum-version guarantee, proof of implicit use or model effectiveness, or a claim about every Codex client.

This source-checkout route is distinct from the officially published directory payload: both the tagged GitHub release and the published directory listing are at `0.7.0`, recorded as separate surfaces. Neither observation proves the other, and no local installation of the directory package is claimed here. The public listing does not expose an archive digest, so the directory payload is not claimed to be byte-identical to either GitHub asset. The source route replaces the retired root `skills/` installer and the old `install.sh` / `uninstall.sh` flow. If another machine still has a manifest-owned Softpowers `0.3.0-rc5` or earlier global layer, follow the [migration guide](docs/migration-from-softpowers.md). Do not manually delete legacy directories based on the maintainer machine's completed retirement receipt.

### Single-skill layout for file-based hosts

For a host that discovers skill folders, use the generated `servotab` router. The pending `0.7.1` source provides the expanded routing described above. The folder layout is verified from source. Host discovery and invocation outside Codex have yet to be verified on a running client.

1. Copy `SKILL.md` and the entire `references/` directory from `plugins/servotab/skills/servotab/` into a `servotab/` skill folder. Include `LICENSE` and `NOTICE.md` from `plugins/servotab/` at the same revision. This provides one entry point and all twelve methods. The router follows the router-side paths in the references.
2. Place that single directory where the host discovers skills. If you already sync the whole Servotab skill tree, select only this router layout in the sync. In local Claude Code, use `.claude/skills/servotab/` for a project or `~/.claude/skills/servotab/` for personal use. Confirm `/servotab` appears in the host's skill menu. [Claude Code skills documentation](https://code.claude.com/docs/en/skills).

If the host lists the skill but regularly misses relevant requests, you can add this hint to its existing local instructions, such as `CLAUDE.md` or `AGENTS.md`.

> Use the available Servotab skill for engineering tasks on code, scripts, configuration, hooks, automation, or services, including outside a repository. Keep clear changes direct. Leave ordinary computer use, conversation, and memory content edits to their usual workflows.

## Use

For ordinary work, ask directly:

```text
Fix the mobile message-bubble shift, identify the root cause, implement the repair, and verify the affected behavior.
```

The router may keep a clear, reversible change direct or read one relevant method when the work carries material pressure. It does not manufacture a plan, worktree, test ritual, subagent, or second review merely because those mechanisms exist. Before deep work it also settles responsibility: a bounded, noisy, or otherwise substantial lane can go to one worker, explicit solo requests stay in the main session, and trivial work or frequent cross-owner decisions are not split for coordination benefit. Coupling alone never forces the main session; the coupled parts of one responsibility simply stay together in whichever single lane owns them.

Release `0.7.0` extends `plan` to form and maintain execution strategy: a settled goal can still leave meaningful sequencing, effort, evidence or recovery decisions. It reuses the current task record, revises only affected work when evidence changes, and saves a durable plan when continuity needs it. With no repository convention, `docs/plans/<task-slug>.md` is a fallback; small clear work can stay inline. Resume from the explicit task entry and check current code and evidence before trusting old completion marks. Planning does not switch the host into Plan Mode or add permission to implement, commit or publish.

This Plan upgrade ships in 0.7.0. Its first bounded live comparison accepted all six candidate attempts and five of six baseline attempts; one baseline recovery omitted unknown historical publication state. This small synthetic study does not establish general effectiveness or an efficiency gain, and full behavioral acceptance remains open. See the [specification](docs/specs/plan-strategy.md), [current implementation plan](docs/plans/plan-strategy.md) and [scenario coverage](evals/plan-strategy.md). Tagged `0.7.0` installation examples select this released source contract.

Invoke a method explicitly when you want precise control:

```text
$review inspect the current dirty diff and report only verified, actionable P0-P2 findings.
```

```text
$tdd establish strict red-green evidence for this stale-cursor regression.
```

```text
$spec-chain turn this approved specification into a complete implementation plan; the current tranche must not replace the full scope.
```

A material-led task can use Incorporate directly:

```text
$incorporate absorb this discussion and feedback into the current project; preserve the choices already made, judge the remaining proposals, and implement and verify the supported changes.
```

The same responsibility can be selected from an ordinary request. Long material may be read in a worker lane, or one worker may own the complete bounded task; the task owner still checks evidence and integrates the result. A reading report is enough only when reading or assessment is the requested outcome.

The 0.6.3 release also handles workspace lifecycle in ordinary language:

```text
Find the workspace for yesterday’s experiment and resume it before creating another checkout.
```

```text
$worktree inspect this repository’s worktrees and recommend what to retain or park; do not delete anything yet.
```

Calling `$worktree` does not request a new checkout. Parking can remove an inactive, unmerged checkout while retaining a durable named branch and restoration route. Directory removal, branch deletion, data disposal, and registration pruning are separate actions. The method protects ignored local data, tracked edits hidden by index flags, detached work, active host tasks, and unavailable storage; already authorized unchanged batch items can proceed while uncertain items remain pending. It adds no cleanup daemon, runtime dependency, or global workspace database.

## Method set

Release `0.7.0` contains thirteen skills: one implicit router and twelve explicit leaves. `incorporate` takes the former `review-feedback` slot; it does not add a thirteenth leaf. The pending `0.7.1` release candidate keeps the same thirteen skills and 70-file topology. Published release artifacts retain the method set recorded for their exact tags.

| Skill | Activation | Purpose |
|---|---|---|
| `servotab` | implicit eligible | Quiet router for engineering work |
| `design` | explicit only | Resolve open feature, interaction, or architecture decisions |
| `spec-chain` | explicit only | Preserve an approved specification across planning and execution |
| `plan` | explicit only | Form and maintain execution strategy, evidence timing and durable task continuity |
| `execute` | explicit only | Implement a clear request or plan through connected slices as a complete outcome |
| `debug` | explicit only | Localize the first violated assumption and repair the root cause |
| `tdd` | explicit only | Apply risk-based test-first work to contracts, state, and regressions |
| `review` | explicit only | Produce one findings-first, evidence-backed implementation review |
| `incorporate` | explicit only | Absorb specified material into the target work, judge its contribution, and verify the adopted effects |
| `verify` | explicit only | Match completion claims to fresh, proportionate evidence |
| `worktree` | explicit only | Choose, reuse, restore, park, and clean up workspaces within explicit authority |
| `delegate` | explicit only | Choose responsibility before deep work; hand a bounded lane to a worker only when it pays |
| `finish` | explicit only | Inspect the final tree and perform only authorized Git or cleanup actions |

Methods do not create authority. Source-complete, installed, activated, committed, deployed, live, submitted, and published remain separate states.

## Source and package architecture

```text
methods/*.md + scripts/skill_catalog.py        canonical method + metadata source
                    │
                    ▼
          scripts/build_skills.py
                    │
                    ▼
plugins/servotab/
├── plugin.json                               portable Agent Plugins manifest
├── .codex-plugin/plugin.json                 compatibility fallback
├── LICENSE + NOTICE.md                       package-local rights boundary
├── skills/servotab/                          implicit router + 12 references
├── skills/{design,...,finish}/               12 explicit leaves
└── assets/                                   curated package assets

.agents/plugins/marketplace.json              repository marketplace entry
PACK_MANIFEST.json                            exact derived payload identity
```

Root `plugins/servotab/plugin.json` is the portable package entry point. The `.codex-plugin/plugin.json` file is generated from its identity fields and OpenAI interface as a compatibility fallback for older Codex package readers. Validation rejects drift between the two projections, and generation refuses invalid portable source before writing.

The twelve method bodies under `methods/*.md` are canonical. `scripts/skill_catalog.py` owns names, descriptions, prompts, activation metadata, and skill-icon source routing. Root `assets/` owns the router projections and twelve leaf-glyph sources. `plugins/servotab/skills/**` is generated projection—including two icon assets per skill—and must not be edited directly. Paper-backed contrast fallbacks remain canonical source assets but are not shipped in the default runtime payload.

Other surfaces have separate jobs:

- `evals/` and `fieldlab-pack.json`: Servotab-owned behavior cases and optional Field Lab subject pack;
- `site/`: Astro static website source, not plugin runtime authority;
- `docs/current-state.md`: volatile release, install, deployment, and publication facts;
- `docs/migration-from-softpowers.md`: supported migration from manifest-owned legacy layers;
- `AGENTS.md`: stable canonical/generated, verification, documentation, and authorization contract.

## Evidence and claim boundaries

The tagged 0.7.0 release contains exactly 70 manifest-owned package files with one implicit router and twelve explicit-only leaves. It retains the portable root manifest, Windows-safe text identity, responsibility routing, workspace lifecycle and connected execution guarantees from earlier releases, then adds Plan strategy, comparative Design/Debug judgments and Incorporate. Its source pack contains thirty cases; twenty-six require semantic review, with sixty-three activation seeds and nineteen adversarial controls. Deterministic fixtures and repository tests do not establish live model behavior.

The 0.7.0 release receipt and public asset readback prove source and package consistency for the tagged revision under the observed checks. They do not prove behavior on every machine, website deployment, installation, activation, or owner acceptance on those separate surfaces. The published official directory listing is at `0.7.0`, which establishes public availability of that listing surface only; it does not expose package bytes, prove local installation, or establish live model effectiveness. Exact checks and remaining behavioral evidence are recorded in the release notes and current state.

The 0.7.1 release candidate has 31 cases, 27 with non-empty semantic-review requirements, 70 activation seeds, and 20 adversarial controls. `archive-retention-boundary` pairs a direct copy edit with one unresolved decision about existing archived notes. Its deterministic checks require the exact copy change and reject a premature retention policy. Semantic review keeps the progress and retention trade-off separate from those file checks. A four-run source-catalog comparison did not show the earlier open-choice text producing external discovery, so 0.7.1 claims no live behavior improvement.

Maintainers with the standalone `fieldlab` CLI may inspect the source-owned subject pack without invoking a target model:

```bash
fieldlab validate fieldlab-pack.json
fieldlab selftest fieldlab-pack.json
fieldlab list fieldlab-pack.json
```

The source pack retains the original twelve controls and three Plan controls, with
four new incorporation controls. See the [field evidence pack](evals/README.md) for the two
new cases and the existing cases whose method trace paths moved to `incorporate`.
All cases have
deterministic fixture checks, but those checks do not execute a target model or
close declared semantic-review requirements. Positive delegation cannot be
asserted by the trace ceiling (`max_subagent_events`), so its canary pairs a
bounded maximum with review requirements that demand evidence of an actual
dispatch and integration; the trivial, explicit-solo, and
capability-unavailable canaries keep `max_subagent_events: 0`. The inspected
Field Lab 0.2 baseline source at `d9f717a` lacks the required public input; Field
Lab main at `b87b14b` now exposes `fieldlab review --requirement-outcomes`. The
then-current nine human-required cases pass Servotab's synthetic
producer-consumer contract check through that CLI. An initial live attempt for
`delegate-bounded-investigation` supported its three semantic requirements but
failed duplicate literal report-label assertions. After those assertions were
removed in favor of the existing semantic review boundary, a separately budgeted
attempt passed deterministic verification, and a new independent review supported
all three requirements; Servotab acceptance returned `accepted`. This evidence is
limited to that pinned workspace-scoped case. The compatible Servotab source is
released, but no 0.6.5 connected-execution or correction-radius case has a live target-model
acceptance receipt, and the release does not itself establish installation or activation.
The incorporation candidate's fixtures and cold-start trials do not constitute a
formal Field Lab acceptance receipt or local installation acceptance.
Any further live synthetic attempt
still requires a new plan and explicit invocation budget; Field Lab does not retry
automatically.

## Release artifacts

The published [Servotab 0.7.0 GitHub Release](https://github.com/IndelibleVivi/servotab/releases/tag/v0.7.0) provides `servotab-0.7.0-source.zip` for the repository marketplace route and `servotab-0.7.0-plugin.zip` with the 70-file plugin payload for an owner-controlled directory upload. Earlier release assets remain immutable historical artifacts. Neither archive installs dependencies or changes a host automatically.

`release-receipt.json` binds both archives to one source commit/tree and the package manifest. `SHA256SUMS` covers both ZIPs and the receipt. Checksums establish consistency, not publisher authentication. Verify the release source and GitHub provenance as well. Maintainer preparation and draft/publish steps are in [Releasing](docs/releasing.md).

## Feedback, support, and security

- [Behavior feedback](https://github.com/IndelibleVivi/servotab/issues/new?template=behavior-feedback.yml): activation, routing, complete-outcome, review/debug/verification quality, or unnecessary overhead;
- [Plugin package bug](https://github.com/IndelibleVivi/servotab/issues/new?template=plugin-package-bug.yml): marketplace discovery, validation, installation, activation, or package assets;
- [Security policy](SECURITY.md): private reporting for vulnerabilities or trust-boundary failures that cannot be disclosed safely in a public issue.

GitHub Issues are public. Remove credentials, tokens, private source, personal data, account details, private paths, local notes, and full private Codex transcripts. Preserve only the smallest public-safe reproduction.

Servotab is skills-only. It adds no Servotab account, backend, database, telemetry service, or network endpoint. Codex and any repositories, terminals, browsers, tools, or external services it uses remain governed by their own permissions and data practices.

## Maintainer checks

Use Python 3.10+ and the pinned `requirements-dev.txt` (PyYAML and Pillow), or the `uv` commands below. These are maintainer dependencies; the skills-only plugin ships neither package.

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

For the website:

```bash
cd site
npm ci
npm test
npm run build
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for canonical edit paths, generated projections, behavior evidence, documentation closure, and contribution terms.

## Related projects

- [MCP Boundary](https://indeliblevivi.github.io/mcp-boundary/) — an MCP engineering skill, Guide, and executable Lab for designing, reviewing, and verifying MCP servers and apps.
- [Worker Routing](https://indeliblevivi.github.io/codex-worker-routing/) — delegate bounded responsibilities to native or optional ACP workers, with a local Dispatch dashboard for inspecting the work.

## Lineage, authorship, and licensing

Servotab migrated from the historical Softpowers codebase while preserving its Git history, release records, licensing boundaries, and provenance. The rename does not relabel earlier versions as Servotab releases.

The project is an independent rewrite inspired conceptually by Jesse Vincent / obra's [`superpowers`](https://github.com/obra/superpowers) and by other mechanisms recorded in [third-party notices](THIRD_PARTY_NOTICES.md) and the repository's public pattern-intake documents. Those sources are not bundled dependencies merely because they informed the design.

Created by Faye & Cove. Published and maintained by Yifei Fang ([@IndelibleVivi](https://github.com/IndelibleVivi)), who is the legal licensor only for project-original material she controls. External contributors and third-party rights holders retain their respective rights.

Project-original functional materials and original documentation use layered terms beginning with the `0.3.0-rc1` line. This is source-available / fair-code distribution, not OSI open source. See [LICENSING.md](LICENSING.md), [LICENSE-HISTORY.md](LICENSE-HISTORY.md), and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for exact path-level terms, the historical MIT boundary, and third-party exceptions.
