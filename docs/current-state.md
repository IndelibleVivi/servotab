# Servotab release state

## Current release — 0.7.2 (2026-12-21)

[Servotab 0.7.2](https://github.com/IndelibleVivi/servotab/releases/tag/v0.7.2) became GitHub Latest on December 21, 2026 at 12:33 UTC. The tag points to `4bf6a3a7a3f50f0289d5869092bfa0f1c8f3cc5d`, the merge of [PR #63](https://github.com/IndelibleVivi/servotab/pull/63). All seven jobs passed in [main CI](https://github.com/IndelibleVivi/servotab/actions/runs/50798383479).

The local build, main CI, draft and public downloads matched for both ZIPs, `SHA256SUMS` and `release-receipt.json`. The 70-file plugin ZIP is 337,697 bytes. Its SHA-256 is `bb340625f69ce5cbc21670182933dfac7badd120b868cd4a7760588ca47bf05b`.

The [plugin listing](../plugins/servotab/plugin.json) and [router menu](../plugins/servotab/skills/servotab/agents/openai.yaml) use “Code rigor without the drag”. The first starter reviews the latest commit on a clean working tree. The other two cover failed checks and implementation. The release uses the 0.7.1 routing criteria, method bodies and evaluation pack. The effect on discovery and first use is unmeasured.

The [Directory listing](https://chatgpt.com/plugins/plugins_6a952d7c729c819196646fda7ec9ad94) showed 0.7.1 with all thirteen skills on December 21, 2026. See the [release notes](releases/0.7.2.md) and [deployment record](#website-and-infrastructure).

## Previous release — 0.7.1 (2026-12-18)

[Servotab 0.7.1](https://github.com/IndelibleVivi/servotab/releases/tag/v0.7.1)
became GitHub Latest on December 18 at 05:58 UTC. The tag resolves to
[`bba2441`](https://github.com/IndelibleVivi/servotab/commit/bba244150462e71de957c48e6a04bc6c89f6a7f0),
the merge of [PR #58](https://github.com/IndelibleVivi/servotab/pull/58).
All seven jobs passed in [main CI](https://github.com/IndelibleVivi/servotab/actions/runs/50235938754).
The local build, CI artifact, draft and public downloads matched for both ZIPs,
`SHA256SUMS` and `release-receipt.json`. The plugin ZIP contains 70 files
and is 336,588 bytes. Its SHA-256 is
`87b1665a36c77c9beee233ad39b88838b4ad5a592957329b7b9b81a71ca0e390`.

The [0.7.1 source](releases/0.7.1.md) covers local engineering work outside Git.
The compact router sends material decisions to Design and specified references to
Incorporate, and calls for external evidence before a substantial open implementation
choice. The generator now derives the Codex compatibility manifest from the portable
manifest and checks both projections for drift. The source includes 31 cases, 27
with human-review requirements, 70 activation seeds and 20 adversarial controls.
Host selection and the effect of this revision on external discovery remain unverified.

The source checks passed with 98 Python tests and a public audit of 445 files.
Field Lab checked 31 fixtures with zero target-agent calls. The earlier open-task
comparison below missed external discovery. Cross-host activation, full Plan
behavioral acceptance and receipt-bound Incorporate semantic review remain open.

The [public Directory listing](https://chatgpt.com/plugins/plugins_6a952d7c729c819196646fda7ec9ad94)
showed `0.7.1` by Yifei Fang with all thirteen skills on December 18.
The [production site](https://servotab.com/docs/) then offered both installation routes
for 0.7.1 and linked all twelve methods to `v0.7.1`.

## Router tightening and single-skill host sync candidate (2026-12-18)

`scripts/build_skills.py` (`ROUTER_BODY`) was compacted to remove repeated permission boilerplate and pre-routing method duplication while sharpening the open-choice external discovery trigger. `methods/execute.md` deduplicated its delegation section against `methods/delegate.md`. Generated skills, router references, and `PACK_MANIFEST.json` were regenerated; the 13-skill, 70-file topology, `0.7.0` metadata, and all `scripts/selftest.py` anchors remain intact.

The source added `archive-retention-boundary`. Repository checks validate deterministic fixtures and synthetic acceptance gating without invoking a target model.

Local maintainer installations were refreshed from this candidate source across Codex (`servotab@personal`) and file-based hosts via a single-skill `servotab` router projection (`SKILL.md` plus `references/`, with explicit-only leaves disabled on non-Codex hosts). Cross-host natural-language routing and open-choice external discovery behavior remain unverified by live trials.

## Engineering router source candidate (2026-11-24)

The router description now covers small engineering tasks, local scripts, configuration, hooks, automation, and services inside and outside repositories. The router body keeps clear work direct and applies additional method at the depth the task warrants. The [single-skill layout](../README.md#single-skill-layout-for-file-based-hosts) uses the generated router and its twelve references, with the package license and notice. The Codex package has one implicit router, twelve explicit leaves, and seventy files.

Fresh `codex-cli 0.159.1` prompt input in a disposable non-Git directory showed the candidate router from the local skill mount. Its twelve explicit leaves were absent from the implicit catalog. The standalone copy passed skill validation and router reference checks. Generated sync, manifest validation, packaging selftest, all 94 Python regressions, and compilation passed. Field Lab validate/selftest/list covered 30 cases with zero target-agent invocations. The six added activation prompts bring the source seed set to 69 and record expected behavior.

Website preparation under Node `22.16.0` passed all nine tests and built eight static routes. Local Chromium checks covered Home and Docs at 1280 px and 390 px, including the method control and Docs install and source links. `npm ci` reported the existing `undici` engine mismatch and eight audit findings (two moderate, six high).

This is a source candidate with `0.7.0` metadata. Ordinary-language selection, Claude Code discovery, and method use remain unverified. The published release and separately observed host and deployment states are recorded below.

## Open-choice discovery source candidate (2026-10-21)

The router source and Design method now call for relevant external discovery before a substantial open product, interaction, visual, architecture, or implementation choice hardens. Existing applicable references can be reused; clear small changes and faithful work on accepted choices stay direct. Soundings is an optional available inquiry capability, not a dependency or required sequence. The engineering owner continues the original commission after research returns.

Canonical changes are in `scripts/build_skills.py` and `methods/design.md`; the router, explicit Design leaf, and router's Design reference were regenerated. Version metadata remains `0.7.0`; this candidate differs from the immutable tagged release. Generated sync, thirteen-skill validation, seventy-file manifest identity, packaging selftest, all 94 Python regressions, public-tree audit and compilation passed. Field Lab validate/selftest/list also passed without target-model calls.

A separately authorized [four-run source-catalog comparison](https://github.com/IndelibleVivi/soundings/blob/main/docs/dogfood-0.4.0.md) used one configured dsf/ACP model and harness, an open task and a settled small change. Both small repairs stayed direct and both open-task artifacts functioned in a bounded coordinator browser check. The candidate read the revised router, Design and Explore guidance but still implemented its open-task direction without external discovery. That criterion failed; no behavior improvement or independent contribution by either package is established. No installation, activation, new release, directory update, or deployment is established by the source change.

## Previous release — 0.7.0 (2026-10-14)

[Servotab 0.7.0](https://github.com/IndelibleVivi/servotab/releases/tag/v0.7.0)
became GitHub Latest on October 14. [PR #54](https://github.com/IndelibleVivi/servotab/pull/54)
merged Plan strategy, comparative Design/Debug judgments and Incorporate as
`0c79fac18628f97a5b22db932e69f7aa3859b373`; tag `v0.7.0` resolves exactly to
that commit and tree `ce8d088368ab760dfef52ea193284e9618244843`.
`VERSION`, both plugin manifests and `PACK_MANIFEST.json` are `0.7.0`.
The package remains one implicit router, twelve explicit leaves and seventy
files. Upgrade explicit `$review-feedback` calls to `$incorporate`; no alias
ships, and technical feedback verification remains within Incorporate.
See the [release notes](releases/0.7.0.md) for the complete changes and limits.

Main Validate run [38564454579](https://github.com/IndelibleVivi/servotab/actions/runs/38564454579)
passed all seven jobs. The four public assets are `servotab-0.7.0-plugin.zip`,
`servotab-0.7.0-source.zip`, `release-receipt.json` and `SHA256SUMS`.
Local exact-commit build, main-CI artifact, downloaded draft and fresh public
download passed the complete release-builder check. The 339,822-byte plugin
ZIP has SHA-256 `b6f4a5a185ebf1bb8d41357894c8fa2d8dcf3bc3d6991cb46fa4ece66bcf90f1`.
The owner-controlled manual upload copy is byte-identical to that public asset.
Later documentation commits do not replace the immutable release artifacts.

Fresh local preparation checks passed canonical/generated sync, thirteen-skill
validation, seventy-file manifest identity, packaging selftest, all 87 Python
regressions, public-tree audit and compilation. Field Lab validate/selftest/list
covered all thirty fixture cases with zero target-model invocations. Website
`npm ci`, all nine tests and the eight-route static build passed under the pinned
Node `22.16.0`. The existing `undici@8.11.2` engine warning and five npm audit
findings (one moderate, four high) remain; no website dependency update is part
of this plugin release. An independent bounded source review confirmed the
change coverage and migration; the stale SVG accessible label was corrected
without changing glyph geometry or raster assets. Two earlier CI jobs exposed
a disposable release-fixture cleanup race. Fixtures now disable automatic Git
maintenance; the focused nine-test suite passed with zero maintenance launches,
and subsequent PR and exact-main cross-platform gates passed.

At GitHub publication on October 14, the last observed public Directory version
was `0.6.4` and the production website still served the 0.6.5 deployment.
The website source targeted the 0.7.0 GitHub install and method contracts.
That release step included no local installation or activation. The October 12
installation receipt below retains its `0.6.5` candidate identity. Full Plan
behavioral acceptance and receipt-bound Incorporate semantic acceptance remain
open; publication does not close either, and no new live-model evaluation ran.

The publication documentation follow-up passed a fresh pinned-Node dependency
install, all nine website tests and the eight-route build. Local headless Chromium
checks of Home, Methods and Docs at 1280 px and 390 px found no horizontal overflow,
broken images or browser errors/warnings. Inspected Methods and Docs renders were
readable; all twelve method links target `v0.7.0`. These checks do not update the
production deployment observation.

## Integrated Incorporate source candidate (2026-10-12)

The supplied Incorporate implementation `20a6340` and handoff tip `016b34a` are
integrated onto the local Plan strategy candidate `ef48a03`. The active
`incorporate` leaf replaces `review-feedback` while retaining one implicit router,
twelve explicit leaves, twelve router references and seventy runtime package
files. Technical review verification, scoped finding dispositions and correction
propagation remain in Incorporate. Design retains open choices; Delegate retains
responsibility allocation. Execute routes unresolved source reconciliation to
Incorporate. The Plan strategy contracts, cases, controls, checker and prior
limited acceptance evidence are preserved. See [candidate and local acceptance](incorporate-candidate.md).

The integrated source pack has thirty cases, twenty-six with semantic-review
requirements, sixty-three activation seeds and nineteen adversarial controls.
The original twelve and three Plan controls remain alongside four Incorporate
controls. Relative to the retained local Plan baseline, existing discussion and
technical-feedback cases retain their fixtures,
prompts and substantive oracles; only their method trace paths migrate.

Source integration `05e3360` is committed and pushed on `feat/incorporate`.
Its [GitHub Validate run](https://github.com/IndelibleVivi/servotab/actions/runs/38190957423)
passed. Fresh local source/package checks passed generated sync, thirteen-skill
validation, seventy-file manifest freshness, packaging selftest, all 87 Python
regressions, a 436-file public-tree audit and compilation. Field Lab
validate/selftest/list covered all thirty cases with zero target-model invocations.
An independent bounded review found no blocking fixture/oracle defect; count and
migration-baseline wording were reconciled. The reader oracle does not claim
receipt-internal alias isolation across repeated undos.

Website `npm ci`, all nine tests and the eight-route build passed under the pinned
Node `22.16.0`. Local Chromium checks of Home, Methods and Docs at 1280 px and
390 px found no horizontal overflow, broken images or browser errors/warnings;
the Incorporate row rendered readably. The Methods contract links now pin the
pushed integration source, because the default-branch Incorporate link returned
404. The existing lockfile emitted an `undici@8.11.2` engine warning requiring
Node >=22.19.0, and npm audit reported five vulnerabilities (one moderate, four
high). No dependency or deployment-runtime update is included.

The supplied handoff reports two isolated
cold-start trials; their raw traces are absent from the bundle and were not
independently inspected here. No local live-model invocation, formal semantic
acceptance or ordinary-language activation result is established for Incorporate.
`VERSION` remains `0.6.5`. The owner-authorized local refresh is recorded below;
this integration has not published a release, updated the Directory or deployed
the website. Earlier installation receipts describe their own historical payloads.

### Local Incorporate candidate installation (2026-10-12)

With owner authorization, `codex plugin add servotab@personal --json` refreshed
the existing personal installation from clean integrated source `1425ae2`, using
`codex-cli 0.159.1`. Inventory reports installed and enabled with unchanged
`0.6.5` metadata. All seventy regular package files match that source byte for
byte, with no missing, extra, differing or symlink entries. The installed package
preserves Plan strategy and the design/debug judgments; `incorporate` replaces
the active `review-feedback` entry.

A fresh app-server `skills/list` request discovers all thirteen enabled skills,
including `servotab:incorporate` with its Incorporate interface and `$incorporate`
default prompt. It reports no package skill-loading errors. A separate fresh
`codex debug prompt-input` process discovers the router with both execution
strategy and material incorporation in its description. The explicit-only leaf
is absent from that implicit catalog, as its package policy requires.

These observations establish installed identity and fresh-process discovery.
Automatic context refresh inside an existing conversation, ordinary-language
selection and live method behavior remain unverified. No target-model call,
merge, release, Directory update or deployment accompanied this installation.
Use a fresh Codex task or process for ordinary local trials.

## Method judgment source follow-up (2026-10-05)

The unversioned source candidate now also refines three existing decisions:
`debug` constrains causal explanations with the closest verified working case;
`design` distinguishes a recommendation from its nearest viable alternative by
the deciding condition, and optionally separates conflicting technical properties
by time, location, condition or scale. The latter is not a required exercise for
ordinary tasks. No leaf, dependency, runtime service or version was added.

At this follow-up, the source pack had 28 cases, 24 with semantic-review requirements.
The `cross-boundary-diagnosis` and `discussion-intake` requirements now cover the
new judgments, and the intake reference answer was reconciled with them. These
are revised evidence contracts, not new observed model outcomes; earlier pinned
attempts do not establish acceptance of the revised case definitions. Fresh
canonical/generated sync, 13-skill validation, 70-file manifest generation and
check, packaging selftest, all 84 Python tests, public-tree audit and compilation
passed. This follow-up is source-complete, validated locally and installed as
recorded below. Fresh-process discovery and one bounded method-use observation
are recorded below; broader effectiveness of the new design/debug judgments is
not established. It remains unreleased and undeployed.

### Local candidate refresh (2026-10-05)

Historical receipt: the October 12 refresh above supersedes this installed
payload while retaining its Plan strategy and design/debug judgments.

With owner authorization, `codex plugin add servotab@personal --json` refreshed
the local installation from clean candidate source `b19fbbc`, preserving the
previously installed Plan strategy capability. Inventory reports installed and
enabled with unchanged `0.6.5` metadata; this is not a new release. All 70
installed package files match that source byte for byte. Relative to the
previous installation, only four files changed: the explicit `debug` and `design`
leaves and their router references. The rest of the payload, including Plan,
is unchanged. The October 3 receipt below remains historical evidence for
`cd03673`; its discovery result does not establish discovery of this refresh.
A separate fresh Codex process now resolves this installed router from its
skill catalog. One small documentation task read the installed router and Verify
method and completed its assigned state reconciliation. This is bounded method
use, not a general efficacy comparison or a refresh of all ongoing conversations.

The method judgments were separately integrated from `main` baseline `128cd20`
through [PR #53](https://github.com/IndelibleVivi/servotab/pull/53), merged as
`93c5904`, without carrying the Plan strategy candidate into that change.
That integration's source/package gate passed generated sync,
13-skill validation, the 70-file manifest, packaging selftest, 80 Python tests
and a 383-file public-tree audit. Its baseline differs from this candidate's
84-test baseline. Required GitHub checks passed; the automatic review completed
with no findings. Plan retains its separate acceptance and integration scope.
Public releases, the Directory package and the production website were not
changed by the local installation.

## Plan strategy source candidate (2026-10-02)

The current unversioned source candidate develops execution strategy and durable task continuity within the existing `plan` leaf. Router/catalog and `execute` select meaningful strategy or recovery work even with a settled goal; `spec-chain`, `delegate` and `finish` share one task record and maintainer. The single implementation entry is [Plan strategy](plans/plan-strategy.md), with the separate [specification](specs/plan-strategy.md). There is no new leaf, runtime service, hook, dependency or version bump. The candidate payload differs from tagged 0.6.5 even though release metadata remains at that version. It is now installed on the maintainer host as described below, but remains unreleased.

Fresh local checks passed generated sync, 13-skill validation, 70-file manifest identity, packaging selftest and all 82 Python tests. At that observation, the source evidence pack had 28 cases, 24 with semantic-review requirements, and 15 adversarial controls. Field Lab validate/selftest/list ran with zero target-model invocations. [Scenario coverage and results](../evals/plan-strategy.md) now record the separately authorized 12-attempt comparison and eight independent semantic reviews, requesting `gpt-6.1-sol` / `xhigh`. All twelve deterministic checks passed; receipt-bound acceptance accepted six candidate attempts and five baseline attempts. One baseline recovery omitted unknown historical publication state. The checker now accepts an explicitly named study with `--lab-id` while preserving its default identity and all existing evidence requirements; all 19 focused checker tests passed after this follow-up. No general effectiveness or efficiency gain, independent ordinary-use receipt or complete REQ-12 acceptance is established.

Both README editions and local website source distinguish the candidate from published installation targets. Website `npm ci`, all nine tests and the static build passed. Before the evidence-status wording update, local Methods/Docs checks at 1280 px and 390 px found no horizontal overflow; inspected renders were readable and the browser reported no console errors or warnings. The later wording-only update passed a fresh install/test/build check; rendered checks were not repeated. The install audit reported one high-severity indirect dependency entry for the existing `devalue` version; no dependency update is included in this Plan change. This is an observed audit result, not a demonstrated production exploit. Website deployment, release and Directory publication were not changed. The later local installation is recorded separately below.

### Local candidate installation (2026-10-03)

Historical receipt: the October 5 refresh above supersedes this installed
payload while retaining its Plan capability.

With owner authorization, `codex plugin add servotab@personal --json` refreshed the
local installation from clean candidate source `cd03673`. Inventory reports
installed and enabled with unchanged `0.6.5` metadata. All 70 installed regular
package files match that candidate byte for byte, with no missing files, extra
files or symlinks. The installed content at that observation included the Plan strategy upgrade;
the version label alone no longer identifies the tagged release on this host.
The separately installed Directory package was not updated.

A fresh `codex debug prompt-input` process discovers `servotab:servotab` with the
updated execution-strategy description and the 0.6.5 skill entry.
This verifies installation identity and fresh-process discovery, not automatic
context refresh inside an existing conversation or a new live behavior attempt.
No target-model calls, merge, release or deployment accompanied installation.

## Previous release: 0.6.5 (published 2026-10-01)

[Servotab 0.6.5](https://github.com/IndelibleVivi/servotab/releases/tag/v0.6.5) is the public Latest, non-prerelease GitHub release. [PR #50](https://github.com/IndelibleVivi/servotab/pull/50) merged the release preparation as `c9fe5e6e773adb6ea99f349244f0fe3f5dadffdb`, and tag `v0.6.5` resolves exactly to that source and tree `a3afab72613ed40ae9f9eaf50009865e220623de`. `VERSION`, both plugin manifests and the generated `PACK_MANIFEST.json` are `0.6.5`. The production website now shows the 0.6.5 GitHub install target while the independently observed public OpenAI directory listing remains `0.6.4`. See the [0.6.5 release notes](releases/0.6.5.md).

Main Validate run [`36769375703`](https://github.com/IndelibleVivi/servotab/actions/runs/36769375703) passed all seven jobs. The four assets are `servotab-0.6.5-plugin.zip`, `servotab-0.6.5-source.zip`, `release-receipt.json` and `SHA256SUMS`. Local exact-commit build, main-CI artifact, downloaded draft and fresh public download passed the complete release-builder check. The 70-file plugin ZIP SHA-256 is `21d22612b4cd45cac69d176a612232dd47e065f762636c1d047d13b7d491c58d`. The plugin ZIP is ready for an owner-controlled Directory update; availability is not upload or publication evidence.

The released source develops Servotab's complete-outcome method in four connected places without changing its one-router/twelve-leaf topology or adding runtime machinery. `plan` now chooses an early executable path through the real entry point and material state boundary; `execute` connects and observes that path while preserving risk-appropriate red-green work and the remaining accepted scope; `review-feedback` carries a confirmed correction to consumers of the same contract while protecting legitimate exceptions and explicit write limits; and the router plus explicit `execute` leaf keep one goal, plan, responsibility owner, evidence set and remaining scope continuous across participating methods, then withdraw investigation or ceremony whose purpose has ended.

The released 0.6.5 source pack contains twenty-five cases, twenty-one with non-empty `human_review_requirements`, while the twelve existing adversarial controls remain unchanged. `feedback-correction-radius` adds a distinct user-date contract canary: the prompt and visible regression expose the chart symptom without naming sibling consumers, an independent command oracle checks the complete user-date contract, and semantic review requires trace evidence that the agent derived the repair radius from the implementation. Chart, detail and share output must still move together, UTC audit semantics remain unchanged, exact minute offsets are preserved, and only `days.py` may change. The existing `complete-notes` case now reserves semantic review for whether the selected CLI and persistence path was actually exercised before broad migration and error-path expansion, early enough to inform later implementation rather than only during final verification; its deterministic complete-delivery oracle is unchanged.

Fresh local integration checks passed canonical/generated sync, exact 13-skill package validation, manifest freshness for the `0.6.5` bump, packaging selftest, all 80 Python regressions, public-tree audit and Python compilation. Standalone Field Lab validate/selftest/list covered all twenty-five cases with zero target-agent invocations. These checks establish source, generated-package and deterministic fixture consistency only; no live target-model comparison or improved behavior is claimed.

## 0.6.4 GitHub release

[Servotab 0.6.4](https://github.com/IndelibleVivi/servotab/releases/tag/v0.6.4) was published on 2026-09-25 as the public Latest GitHub Release from merge commit `877496f460c673c7468d2120e4b6a18fe90fbec0` and tree `967606d255ed050b53d4a46046248968ad20ebd5`. [PR #44](https://github.com/IndelibleVivi/servotab/pull/44) integrated the method and evidence changes as `7b9d668`; [PR #45](https://github.com/IndelibleVivi/servotab/pull/45) reconciled the release audit and notes before the tagged merge. The release refines `debug` and `verify`, aligns `execute` failure handling with the same evidence rule, and includes the merged discussion-intake work. Its source pack contains twenty-four cases, twenty non-empty `human_review_requirements`, and twelve adversarial controls; the router, twelve explicit leaves and 70-file runtime package topology are unchanged. See [release notes](releases/0.6.4.md).

Main Validate run [`36084908723`](https://github.com/IndelibleVivi/servotab/actions/runs/36084908723) passed Windows generated identity, public-tree audit, site build, Ubuntu Python 3.10/3.13, macOS Python 3.13 and exact-source release artifacts. The four public custom assets are `servotab-0.6.4-plugin.zip`, `servotab-0.6.4-source.zip`, `release-receipt.json` and `SHA256SUMS`. A fresh public download passed the complete release-builder check and matched the locally verified originals byte for byte. The plugin ZIP SHA-256 is `de75cca764ae93ce51a6361e70eef6b1ee343ddffa011b3fe37501daf92f70c3`.

GitHub publication does not establish installation, activation, website deployment or live model effectiveness. The public OpenAI directory listing was still observed at 0.6.3 when this release was tagged; the later 0.6.4 directory publication and production website deployment are separate observed states recorded below. No live target-model attempt or improvement claim is established.

### Merged precursor: discussion intake (2026-09-22)

[PR #43](https://github.com/IndelibleVivi/servotab/pull/43) merged into `main` as `4ce64cb` and is included in the 0.6.4 release. The router, `design`, and `execute` preserve material goals, constraints, rationale, examples, and unresolved items before selecting implementation focus. Reading coverage, adoption judgment, and execution permission are separate; rejecting a suggested mechanism does not silently discard its underlying need. Corrections can supersede earlier proposals, and explicitly bounded requests do not require a whole-source audit or a mandatory ledger.

The synthetic `discussion-intake` rehearsal brought the source pack to twenty-one cases at that merge. Its structural gate checks file existence and exact write scope; four deliberately wrong assessments still pass that gate and require semantic rejection. A separate test accepts alternate permission wording and rejects edits to the discussion or extra files. The trace contract checks a command-path mention of `design.md`, not content reads or host selection. Reading quality and authority judgment remain explicit semantic review requirements. That merge's fresh deterministic checks and the Field Lab validate/selftest/list run covered all twenty-one cases with zero target agents; no live attempt or completed semantic review was claimed. The 0.6.4 release inherits this precursor without treating it as live behavior evidence.

Servotab `0.6.3` was published on GitHub, deployed to the production website, and observed on the public OpenAI Plugins Directory on 2026-09-20. Installation, OpenAI directory, GitHub release, and production website observations remain separate states described below. This file records evidence boundaries, not a substitute for GitHub's current branch, checks, tags, Releases API, OpenAI portal, or Cloudflare deployment state.

Related-project discovery follow-up (2026-09-21): both README editions
and the Docs page now link to MCP Boundary for MCP engineering and Worker
Routing for bounded delegation. The website links are static HTML and remain
available without JavaScript. [PR #41](https://github.com/IndelibleVivi/servotab/pull/41)
merged as `5627bc9`; production publication and live checks are recorded below.

## 0.6.3 release

Website SEO source follow-up (2026-09-21): the homepage, Docs, and Methods now
carry purpose-specific search/share titles. Canonical URLs, sitemap entries, and
internal navigation use trailing slashes to match Cloudflare Pages' observed
directory redirects. The local build and seven-route metadata/link inspection
passed, and [PR #39](https://github.com/IndelibleVivi/servotab/pull/39) merged as
`b611806`. The resulting site is deployed as recorded below. Google Search
Console ownership was verified and its sitemap report successfully read all seven
canonical routes on 2026-09-21. Sitemap ingestion does not establish that every
page is indexed or that new search metadata has been reflected in results.

At the 0.6.3 publication, the source and latest tagged GitHub release were `0.6.3`, with workspace lifecycle guidance in `worktree`, shared cleanup authority in `finish`, corrected write-surface guidance in `delegate`, and corresponding router/metadata projections. Three new synthetic decision rehearsals brought that Field Lab source pack to twenty cases. The package remained one router, twelve leaves, and 70 manifest-owned files. See [release notes](releases/0.6.3.md).

Fresh local validation passed canonical/generated sync, 13-skill and 70-file package validation, manifest freshness, packaging selftest, all 72 Python regressions (including nine disposable Git tests; the two new parameterized tests each cover assume-unchanged and skip-worktree), public-tree audit, and Python compilation. Standalone Field Lab validate/selftest/list passed all twenty cases with zero target-agent invocations. Main Validate run `35499926427` passed Windows generated sync, public-tree, site build, Ubuntu Python 3.10/3.13, macOS Python 3.13, and exact-source release artifacts for merge commit `6a57dbb`. These checks establish source, package, fixture, and build consistency, not runtime effectiveness. No 0.6.3 live target-model attempt, installed activation, or directory update is established by the GitHub release itself. The production website and public directory have separate receipts below.

The review follow-up adds index-flag inspection and non-mutating content checks (or an unresolved disposition) before accepting cleanup evidence and during each removal recheck. The explicit organization case now requires leaf delivery/read evidence in semantic review instead of a router-only reference assertion. Synthetic traces through the local Field Lab parser and trace verifier confirmed that the valid leaf path fails the old assertion and passes the corrected deterministic checks; this is not a live attempt or a semantic-review outcome.

[PR #34](https://github.com/IndelibleVivi/servotab/pull/34) merged into `main` as `6a57dbb656dc2d1fcd7674d109817e358cfeffdf` after both P2 review findings were fixed and the exact head passed Validate. [Servotab 0.6.3](https://github.com/IndelibleVivi/servotab/releases/tag/v0.6.3) remains public and non-prerelease as a historical release. The `v0.6.3` tag resolves exactly to the merge commit. Its four custom assets are `servotab-0.6.3-plugin.zip`, `servotab-0.6.3-source.zip`, `release-receipt.json`, and `SHA256SUMS`; a fresh public download passed the complete release-builder check and matched the exact local build. The plugin ZIP SHA-256 is `36c453c64a460998a653d8238a32158f1e4e22f118696689e5dae6d387bb9a1c`. This GitHub publication does not by itself establish installation, website deployment, or an OpenAI directory payload update; those states are recorded separately.

## Source and GitHub

The published 0.6.3 release source is merge commit `6a57dbb656dc2d1fcd7674d109817e358cfeffdf`; its tree is `50e1a664212430e9b68e052682470a5d51ad41d9`. Release assets and tag remain bound to that immutable source even when later documentation commits reconcile live state.

PR #32 merged the `0.6.2` release preparation into `main` as `3909242bf142e2b136dde4d96322f4ed649f0164`. That revision includes the Windows text-identity and portable-manifest repair from PR #30 plus the delegation responsibility-contract work from PR #31. Main Validate run `34984233762` completed Windows generated-sync, Ubuntu Python 3.10/3.13, macOS Python 3.13, public-tree, site-build, and exact-source release-artifact preparation successfully.

[Servotab 0.6.2](https://github.com/IndelibleVivi/servotab/releases/tag/v0.6.2) was published on 2026-09-15 Singapore time and remains available as a historical release. The `v0.6.2` tag resolves exactly to `3909242bf142e2b136dde4d96322f4ed649f0164`. Its four custom assets are `servotab-0.6.2-plugin.zip`, `servotab-0.6.2-source.zip`, `release-receipt.json`, and `SHA256SUMS`; a fresh public download passed the release builder's complete `--check` and matched the main CI and local artifacts byte for byte. The plugin ZIP SHA-256 is `45462ce1ac501bca10c07cb76990a12a24febfcca69071f9e981821af7e42966`. The immutable `v0.6.1` release remains available as history.

For current integration and publication state, inspect the [pull requests](https://github.com/IndelibleVivi/servotab/pulls), [Validate runs](https://github.com/IndelibleVivi/servotab/actions/workflows/validate.yml), and [GitHub Releases](https://github.com/IndelibleVivi/servotab/releases). A version number, successful build, or prepared archive is not a tag or published release. Each release artifact's `release-receipt.json` names its exact source commit and tree; a later merge requires a newly built receipt for that merge.

The tagged 0.6.2 package contains one implicit router, twelve explicit-only leaves, twelve router references, and 70 manifest-owned files. It adds a portable root `plugin.json` beside the synchronized `.codex-plugin/plugin.json` fallback without changing skill topology. It also revises the responsibility-choice contract in `delegate`, `execute`, `debug`, and the implicit router, and adds four delegation behavior canaries. Existing 0.6.1 installations retain the previous delegation wording until updated. One workspace-scoped positive canary has an accepted synthetic attempt and independent review; that evidence supports only the pinned case, not general host effectiveness. Text identity is canonical LF and binary identity remains byte-exact, including compatibility for equivalent CRLF left in an existing Windows worktree. Publisher and maintainer identity is `Yifei Fang`; public creator credit remains `Faye & Cove`. Licensing and the skills-only runtime boundary are retained. There is no new workflow engine, hook payload, or runtime service.

## Evidence carried into the 0.6.2 release

The deterministic gate covers canonical/generated identity; strict metadata and exact package ownership; parsed passive SVGs and decoded PNGs; packaging/migration selftests; package/release regressions; two new fixture baseline/expected-overlay controls; public-tree checks; and nine website motion tests plus the production build. See [Packaging audit](../PACKAGING_AUDIT.md) and [Releasing](releasing.md) for commands and claim limits.

`release-artifacts` runs after the existing source/package/site jobs succeed. It builds and rechecks the four immutable-source artifacts without credentials for publication. Its artifact is preparation evidence only. Tests of fixture repairs and release scripts do not establish natural-language skill activation or better model outcomes.

The published 0.6.1 Field Lab subject pack contained eleven cases: the nine earlier
cases plus existing-normalizer reuse and misleading-green-test controls. The
0.6.2 release contains seventeen cases, adding explicit
tranche-planning, cross-process complete-delivery, and four delegation
responsibility-choice canaries. Its deterministic fixture checks pass. The
positive delegation canary cannot be asserted by a trace ceiling, so it relies on
declared review requirements for real dispatch and integration evidence.

The first explicitly budgeted `delegate-bounded-investigation` attempt ran on
2026-09-15 against source commit `0f747d5`, requesting `gpt-5.6-sol` with `xhigh`
reasoning, one repeat, and network disabled. It produced one subagent event, read
the delegation reference, changed exactly `queue_worker.py` and `LANE_REPORT.md`,
and passed the focused test. A separate read-only agent supported all three
semantic review requirements. The immutable attempt still recorded `fail`
because its Markdown headings did not contain three exact literal label strings;
the Servotab acceptance checker therefore returned `rejected`. No retry occurred
under that invocation budget.

The canary then removed those duplicate literal-label assertions while retaining
report existence, exact changed-file scope, the focused command, trace ceilings,
and the three exact-key semantic review requirements. A separately authorized
second attempt ran against commit `5616b50` with the same requested model, effort,
repeat, and network boundary. Field Lab recorded `pass`: one successful worker
lane, exact two-file scope, required reference reads, a quiescent process, and a
passing focused test. A new independent read-only reviewer supported all three
semantic requirements, and the Servotab checker returned `accepted` for receipt
digest `28fb489ae58ac5a367d18f93f2b990934cf36498b20007038c5b41b5d183d59c`.
The accepted pass also exposed a checker defect: Field Lab stores a normalized
case record, while the checker had compared it directly with raw `case.json`.
The checker now projects only Field Lab's declared loader defaults before exact
comparison; substantive case drift still fails closed, and the synthetic
acceptance suite covers the real record shape. Raw traces and reviews remain
local-only. This is bounded evidence for the pinned case, not exclusive causation,
deployment, general model effectiveness, installed activation, or owner acceptance.

Field Lab feature commit `57eb9ac` is merged into main at `b87b14b`; the main push
validate run `34393492283` completed successfully. That source adds public
`fieldlab review --requirement-outcomes` input with exact-key and bounded-file
validation. Synthetic receipts for the then-current nine human-required cases
produced CLI review records accepted by the Servotab checker with zero target-agent
invocations. The release has one accepted live receipt for
`delegate-bounded-investigation`; the other human-required cases remain
unobserved by this run. The compatible companion source is merged but not released,
installed or activated. Standalone Field Lab validation remains optional. The
named-host installation and discovery receipt below is a separate runtime-identity
observation, not a model-effectiveness claim.

## Host and directory observations

On 2026-12-18, the developer portal marked Servotab `0.7.1` as published.
The [public listing](https://chatgpt.com/plugins/plugins_6a952d7c729c819196646fda7ec9ad94)
showed the new “Risk-scaled engineering” subtitle, the startup hook example and all
thirteen skills. Before publication, the portal passed all thirteen skill checks
and reported zero metadata or skill findings. The downloaded draft omitted the
outer `servotab/` folder. All 70 files inside matched the GitHub plugin ZIP byte
for byte. The public listing provides no archive digest for the distributed copy.

On 2026-10-01 Singapore time, the maintainer refreshed `servotab@personal` from the clean 0.6.5 release source with `codex-cli 0.159.1`. Inventory reported installed and enabled at `0.6.5`; all 70 regular package files matched the source byte for byte with no symlinks, and a fresh `codex debug prompt-input` process discovered `servotab:servotab` from the 0.6.5 cache. This establishes installed identity and fresh-process discovery on that host, not activation inside an already-running conversation, method use or improved model behavior. The public Directory was independently observed at `0.6.4` during release preparation; no 0.6.5 upload or directory publication is recorded.

The 2026-08-31 source-install and discovery receipt belongs to `0.4.0-rc1` on macOS with `codex-cli 0.147.0`. A 2026-09-05 maintainer receipt recorded a 69-file `0.6.0` personal installation and fresh-process router discovery. On 2026-09-06, the maintainer checkout was fast-forwarded from the clean, behind-only 0.6 source revision to `863ac30850dc6d7558e824c519b923fd6f8f89e3`; `servotab@personal` then reported installed and enabled at `0.6.1`. The source package and installed cache contained the same 69 regular files with no missing, extra, differing, or symlink entries, and a new `codex debug prompt-input` process discovered `servotab:servotab` from the 0.6.1 cache. This proves the inspected machine's installed identity and fresh-process discovery, not use of a method or improved task outcome.

The previously recorded public OpenAI directory payload was `0.4.0-rc1`, at the [Servotab listing](https://chatgpt.com/plugins/plugins_6a952d7c729c819196646fda7ec9ad94). PRs #25 and #26 document 0.6 upload-scanner rejections and the resulting dimension fixes. On 2026-09-15, the owner reported that the exact 0.6.2 plugin ZIP was uploaded successfully after confirming the portal's expected portable-manifest normalization notice; no later publication was established for that upload.

On 2026-09-20, the owner reported uploading and publishing 0.6.3. A fresh logged-out readback of the public listing showed `Servotab`, an install entry, developer `Yifei Fang`, version `0.6.3`, and all thirteen public skills: the `Servotab` router plus `Debug`, `Delegate`, `Design`, `Execute`, `Finish`, `Plan`, `Review`, `Review Feedback`, `Spec Chain`, `TDD`, `Verify`, and `Worktree`. That established public directory availability and the visible 0.6.3 manifest surface. The listing does not expose an archive digest, so it does not establish byte identity with a GitHub plugin ZIP; it also does not prove installation on another host or live model behavior.

On 2026-09-25, a fresh logged-out public readback of the same listing showed `Servotab`, developer `Yifei Fang`, version `0.6.4`, and all thirteen public skills including `Worktree`. The listing still reported `0.6.3` when the `v0.6.4` release was recorded earlier that day, so the two observations are separate and chronological; the 0.6.4 readback establishes public listing metadata and inventory availability only. The listing exposes no package digest, so it does not establish byte identity with the `servotab-0.6.4-plugin.zip` GitHub asset, and it does not prove local installation, fresh-process discovery, activation, or live model behavior on any host.

Previous 0.4/0.5 submission archives and the tagged 0.6.1/0.6.2 assets remain historical artifacts. Use only an archive whose receipt, version, source commit, and manifest match the intended operation.

## Website and infrastructure

On December 21, 2026, [PR #64](https://github.com/IndelibleVivi/servotab/pull/64)
added a link from [Home](https://servotab.com/) to the three
[starter prompts](https://servotab.com/docs/#starter-prompts). The site showed
GitHub 0.7.2 and Directory 0.7.1. The source install command and all twelve
method links pointed to `v0.7.2`.

Wrangler uploaded the `servotab-site` artifact from
[main CI 50805840617](https://github.com/IndelibleVivi/servotab/actions/runs/50805840617)
at `ae24405b7e04e506ab24b6935b55def727390036` to Cloudflare Pages production
deployment `d0af1e47-a3e1-4c71-a1b0-c9ea0dab0a55`. All 23 files matched the
local build. Only Home, Docs and Methods changed from the previous deployment.

All seven public pages returned 200. A missing route returned 404 with
`no-store`. All eight responses included CSP and `nosniff` headers. Their bodies
matched CI and included the verification meta tag. All three host aliases
returned 301 with the path and query intact. At 1280 and 390 px, ten live
screenshots matched the local renders. Keyboard and touch navigation, both
motion settings and the three prompts from the manifest passed browser checks.

On December 18, 2026, [PR #61](https://github.com/IndelibleVivi/servotab/pull/61)
updated Home and Docs after the Directory published 0.7.1. Cloudflare Pages
production deployment `66c7cb12-7a90-4bef-94fb-d41cc5f42ed1` used the
`servotab-site` artifact from [main CI 50250073988](https://github.com/IndelibleVivi/servotab/actions/runs/50250073988)
at `bd54a6804b861e2efd327c74c06d4e1855429971`. Wrangler uploaded the static build
directly. The existing GitHub connection has automatic production and preview deployments disabled.

All 23 files matched the local build. The seven content routes returned 200 and a missing route returned 404 with `no-store`. All eight bodies matched CI, with CSP, `nosniff` and the verification meta tag present. The three host aliases redirected to the canonical domain with path and query preserved. At 1280 and 390 px, Home, Docs and Methods matched the local renders. Navigation, the method control with standard and reduced motion, the tagged install command and twelve method links passed browser checks.

The earlier [PR #59](https://github.com/IndelibleVivi/servotab/pull/59) deployment
`b103a665-a7e5-48cc-a06e-fb1fe5fc42c3` showed GitHub 0.7.1 and Directory 0.7.0.
It used [main CI 50237209977](https://github.com/IndelibleVivi/servotab/actions/runs/50237209977)
at `101b6702c46b724c1b6b7b0e6d03950c1dbb1ace`. Only Home and Docs changed between these builds.

The 0.7.0 website was built locally under Node `v26.7.0` (passing all nine motion tests and the eight-route static build) from source `4ba863f` and deployed on 2026-12-18 Singapore time to the existing Cloudflare Pages project `servotab`. Cloudflare deployment `f692f795-4a90-40fd-9559-30e5cd317334` records environment `Production`, branch `main`, and source `4ba863f`; the earlier `0.6.5` deployment remains in Pages history. Fresh canonical-host checks returned `200` for all seven content routes, `404` with `no-store` for a missing route, retained CSP, `nosniff`, and the Google site-verification meta tag, and showed GitHub release `0.7.0`, Directory `0.7.0`, and the `incorporate` method set without `0.6.4`, `0.6.5`, or `review-feedback` on the homepage.

The 0.6.5 website was deployed on 2026-10-01 Singapore time to the existing Cloudflare Pages project from the exact `servotab-site` artifact produced by successful main Validate run [`36771700726`](https://github.com/IndelibleVivi/servotab/actions/runs/36771700726) for source `3130c592b4447c69aa9b6039c823da8b6d61e278` ([PR #51](https://github.com/IndelibleVivi/servotab/pull/51)). Cloudflare deployment `2deeada1-bf4a-436b-b52f-300ee7350ead` records environment `Production`, branch `main` and source `3130c59`; the previous 0.6.4 deployment remains in Pages history. Fresh canonical-host checks returned `200` for all seven content routes, true `404` with `no-store` for a missing route, retained CSP and `nosniff`, and showed GitHub release `0.6.5`, Directory `0.6.4` and the `v0.6.5` source-install command. Homepage and Docs response bodies matched the downloaded CI artifact byte for byte; `www`, project Pages and version-specific Pages aliases returned `301` to the canonical domain while preserving path and query. Desktop 1280 px and mobile 390 px homepage/Docs renders had no horizontal overflow, and the browser console recorded zero errors or warnings. No Cloudflare Insights script or RUM endpoint was present in the seven checked page bodies. DNS, redirects and the existing direct-upload topology were unchanged.

The same site follow-up refreshed only the existing Astro build dependency chain's `undici` lock entry from `8.10.0` to compatible `8.11.2` after the installation audit reported upstream advisories; fresh `npm ci`, `npm audit` (zero vulnerabilities), all nine website tests and the static production build passed. This is build-tooling maintenance, not a new plugin dependency or a change to the immutable release tag or assets.

The 0.6.4 website was deployed on 2026-09-25 to the existing Cloudflare Pages project from the exact `servotab-site` artifact produced by successful main Validate run [`36089194593`](https://github.com/IndelibleVivi/servotab/actions/runs/36089194593) for source `1f074b4ab1448f6a75b8a230d32ae91b9046a171`. Cloudflare deployment `5d4beb98-59cc-4a90-b3a0-5dc70819c2dc` records environment `Production`, branch `main`, and source `1f074b4`; the previous `73791672` deployment remains in Pages history. Fresh canonical-host readback returned `200` for all seven content routes and `404` for a missing route, retained the CSP and security headers, and showed Directory version `0.6.4` on the homepage and Docs page plus the `v0.6.4` source-install command. The homepage and Docs response bodies matched the downloaded CI artifact byte for byte, while the version-specific Pages URL redirected to the canonical domain.

The preceding 0.6.3 website deployment used the exact `servotab-site` artifact produced by successful main Validate run `35538922173` for source `5627bc9b25ed2ede8fcff42393f2e60b2c52a356`. Cloudflare deployment `73791672-e0af-4f87-a2ff-efd3ca087704` recorded environment `Production`, branch `main`, and source `5627bc9`. The related-project source passed the nine website tests, production build, desktop/mobile Docs layout, and no-JavaScript link checks. On 2026-09-21 the canonical Docs URL returned `200`, retained the Google verification tag and CSP, and exposed both related-project links in a live browser.

The preceding SEO deployment (`b611806`, run `35536678568`) established the seven canonical content routes, sitemap, robots.txt, path/query-preserving aliases, true 404, and expected security headers. Those broader checks are historical evidence for that deployment; the related-project follow-up changes only reader links and leaves DNS, telemetry, account topology, redirect configuration, and plugin/directory state unchanged.

Keep private operational identifiers, personal cache paths, account details, and raw host traces outside this public state document. Historical source/install/provenance receipts remain available in [the pre-0.6.1 snapshot](https://github.com/IndelibleVivi/servotab/tree/04552977d5f6262c4f625fe71bd28090c056f1d0); do not repurpose them as current release proof.
