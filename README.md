# Servotab for Codex

English | [简体中文](README.zh-CN.md)

[![Validate](https://github.com/IndelibleVivi/servotab/actions/workflows/validate.yml/badge.svg)](https://github.com/IndelibleVivi/servotab/actions/workflows/validate.yml)
[![License: layered](https://img.shields.io/badge/license-SUL--1.0%20%2B%20CC%20BY--NC--SA%204.0-blue.svg)](LICENSING.md)

Servotab is an independent, community-maintained plugin that helps Codex plan, implement, debug, and review changes.

A typo in a timeout message calls for a quick edit. Shorten the timeout itself and a retry could start while the first request is still running. Servotab helps Codex trace both requests and check for duplicate writes.

> Method as exponent, not machinery.

**[GitHub release 0.7.1](https://github.com/IndelibleVivi/servotab/releases/tag/v0.7.1)** covers engineering tasks outside Git, including local scripts, configuration, startup hooks, automation and services. A clear edit can proceed while a separate decision stays open. See the [release notes](docs/releases/0.7.1.md).

The [OpenAI Plugins Directory](https://chatgpt.com/plugins/plugins_6a952d7c729c819196646fda7ec9ad94) lists **0.7.1** by Yifei Fang with all thirteen skills. See [current state](docs/current-state.md) for publication records.

**Upgrading from before 0.7.0?** Replace `$review-feedback` calls and saved method paths with `$incorporate`. This method handles specified references, discussions and technical review feedback.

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

For substantial open decisions about product behavior, interaction, visuals, architecture or implementation, the router asks for relevant examples or current documentation. It can use Soundings when available. Routine file organization, conversation and edits to memory content stay outside the engineering workflow.

## Install

Open the [official Servotab listing](https://chatgpt.com/plugins/plugins_6a952d7c729c819196646fda7ec9ad94) in ChatGPT to add the publicly available plugin.

To inspect or install the tagged 0.7.1 package through the repository marketplace, run the following commands in a terminal.

```bash
git clone --branch v0.7.1 --depth 1 https://github.com/IndelibleVivi/servotab.git
cd servotab
codex plugin marketplace add .
codex plugin add servotab@personal
```

The repository marketplace is named `personal`; it resolves `servotab@personal` to the generated plugin package under `plugins/servotab/`.

Open a fresh Codex task or process after installation so skill discovery is rebuilt. Confirm the installed and enabled package with:

```bash
codex plugin list --marketplace personal
```

For the `0.7.1` checkout, look for this entry in the output.

```text
servotab@personal  installed, enabled  0.7.1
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

The public Directory displays a version and skill inventory. Verify your installed copy with the commands above. For a manifest-owned Softpowers `0.3.0-rc5` or earlier global layer, follow the [migration guide](docs/migration-from-softpowers.md) before retiring any files.

### Single-skill layout for file-based hosts

For a host that discovers skill folders, use the generated `servotab` router from `v0.7.1`. The folder layout has been checked against the release files. Discovery and invocation outside Codex still need testing on a running client.

1. Copy `SKILL.md` and the entire `references/` directory from `plugins/servotab/skills/servotab/` into a `servotab/` skill folder. Include `LICENSE` and `NOTICE.md` from `plugins/servotab/` at the same revision. This provides one entry point and all twelve methods. The router follows the router-side paths in the references.
2. Place that single directory where the host discovers skills. If you already sync the whole Servotab skill tree, select only this router layout in the sync. In local Claude Code, use `.claude/skills/servotab/` for a project or `~/.claude/skills/servotab/` for personal use. Confirm `/servotab` appears in the host's skill menu. [Claude Code skills documentation](https://code.claude.com/docs/en/skills).

If the host lists the skill but regularly misses relevant requests, you can add this hint to its existing local instructions, such as `CLAUDE.md` or `AGENTS.md`.

> Use the available Servotab skill for engineering tasks on code, scripts, configuration, hooks, automation, or services, including outside a repository. Keep clear changes direct. Leave ordinary computer use, conversation, and memory content edits to their usual workflows.

## Use

Describe the task in your own words, or start with `$servotab` to call Servotab directly.

```text
Fix the mobile message-bubble shift, identify the root cause, implement the repair, and verify the affected behavior.
```

For a first look in a Git repository, try the review prompt from the [0.7.2 source candidate](plugins/servotab/plugin.json).

```text
Use $review to check my diff, or the latest commit if the working tree is clean. Report only bugs you can demonstrate.
```

The router may keep a clear, reversible change direct or read one relevant method when the work carries material pressure. It does not manufacture a plan, worktree, test ritual, subagent, or second review merely because those mechanisms exist. Before deep work it also settles responsibility: a bounded, noisy, or otherwise substantial lane can go to one worker, explicit solo requests stay in the main session, and trivial work or frequent cross-owner decisions are not split for coordination benefit. Coupling alone never forces the main session; the coupled parts of one responsibility simply stay together in whichever single lane owns them.

Release `0.7.0` extends `plan` to form and maintain execution strategy: a settled goal can still leave meaningful sequencing, effort, evidence or recovery decisions. It reuses the current task record, revises only affected work when evidence changes, and saves a durable plan when continuity needs it. With no repository convention, `docs/plans/<task-slug>.md` is a fallback; small clear work can stay inline. Resume from the explicit task entry and check current code and evidence before trusting old completion marks. Planning does not switch the host into Plan Mode or add permission to implement, commit or publish.

This Plan upgrade shipped in 0.7.0. Its first bounded live comparison accepted all six candidate attempts and five of six baseline attempts; one baseline recovery omitted unknown historical publication state. This small synthetic study does not establish general effectiveness or an efficiency gain, and full behavioral acceptance remains open. See the [specification](docs/specs/plan-strategy.md), [current implementation plan](docs/plans/plan-strategy.md) and [scenario coverage](evals/plan-strategy.md).

You can also pick a specific method for a regression or an approved spec.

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

Servotab `0.7.1` contains one implicit router and twelve explicit methods. These thirteen skills use the same names as `0.7.0`.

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

The `v0.7.1` receipt binds the 70-file plugin to its source revision. The local build, main CI artifact, draft and public downloads matched byte for byte. The Directory lists its own version and provides no package digest.

The 0.7.1 source pack contains 31 cases, 27 requiring human review, 70 activation prompts and 20 adversarial controls. `archive-retention-boundary` checks that a copy edit lands while the retention policy for existing notes stays open. An earlier four-run comparison missed external discovery on an open task. Live routing and discovery with this revision still need testing.

Maintainers with the standalone `fieldlab` CLI may inspect the source-owned subject pack without invoking a target model:

```bash
fieldlab validate fieldlab-pack.json
fieldlab selftest fieldlab-pack.json
fieldlab list fieldlab-pack.json
```

The [field evidence pack](evals/README.md) has twelve original controls, three
for Plan, four for Incorporate and one for archive retention. All cases have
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

The [Servotab 0.7.1 GitHub release](https://github.com/IndelibleVivi/servotab/releases/tag/v0.7.1) provides `servotab-0.7.1-source.zip` for the repository marketplace and `servotab-0.7.1-plugin.zip` for the 70-file plugin payload. Installation and Directory updates are separate steps.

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
