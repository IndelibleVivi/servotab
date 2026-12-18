# Servotab for Codex

[English](README.md) | 简体中文

[![Validate](https://github.com/IndelibleVivi/servotab/actions/workflows/validate.yml/badge.svg)](https://github.com/IndelibleVivi/servotab/actions/workflows/validate.yml)
[![License: layered](https://img.shields.io/badge/license-SUL--1.0%20%2B%20CC%20BY--NC--SA%204.0-blue.svg)](LICENSING.md)

Servotab 是一个 independent、community-maintained 的 Codex engineering plugin：清楚的改动保持直接，风险和不确定性升高时才加载更强的方法，最后用 fresh evidence 关闭真实 outcome。

> Method as exponent, not machinery.

最新 GitHub release：**[`0.7.0`](https://github.com/IndelibleVivi/servotab/releases/tag/v0.7.0)**，汇总 Plan strategy、持久任务连续性、Design/Debug 对照判断与 Incorporate。Package 仍为一个 implicit router、十二个 explicit leaves、70 个文件，不新增 runtime machinery。见 [0.7.0 release notes](docs/releases/0.7.0.md)。Tag 与 release receipt 证明 exact source 和 package identity，但不证明已安装、部署网站、更新目录或改善 live model behavior。

经 owner 确认的 [OpenAI Plugins Directory listing](https://chatgpt.com/plugins/plugins_6a952d7c729c819196646fda7ec9ad94) 已发布版本 `0.7.0`、开发者 `Yifei Fang`，并列出包含 `Incorporate` 与 `Worktree` 在内的完整 13 个 Servotab skills。GitHub release 与 Directory publication 依旧作为独立状态记录，listing 本身不暴露 package digest。具体证据和边界见 [current state](docs/current-state.md)。

**升级到 0.7.0：** 把旧的显式 `$review-feedback` 调用与保存的 method-path references 改为 `$incorporate`。新包不提供 compatibility alias；技术 review 核实与 shared-contract correction 继续保留在 Incorporate 内。旧 tagged archives 与另行观察的 Directory payload 保留各自发布时的 method set。

**[0.7.1 候选版](docs/releases/0.7.1.md)** 把工程入口扩展到 Git 仓库外的脚本、配置、启动钩子、自动化和服务。一项请求里既有明确的小改，又有待定的决策时，可以先完成独立的小改。指定的参考资料与反馈交给 `incorporate` 处理。

## 它做什么

Servotab 保持四个稳定承诺：

- Clear changes stay direct.
- Risk brings stronger method.
- Fresh evidence closes the loop.
- The requested outcome stays whole.

用平常的话描述工程任务就好。Codex plugin 中只有 `servotab` router 可以隐式调用，其余 12 个 leaf 都是显式快捷入口。任务范围、Git 操作和部署仍由你的请求、适用规则和宿主权限决定。

日志、截图、review、旧计划或 generated artifact 中可以同时包含 evidence、inspiration 和已经采纳的要求。具体作用由当前请求决定；材料不会自动授权自己，也不会因为被写进文件就变成当前 specification。

[Incorporate](methods/incorporate.md) 负责让指定讨论、反馈、研究和参考对目标项目产生恰当影响：先覆盖重要贡献，再选择实施重点；结合上下文理解纠正，同时保留用户明确选择的形式及其目的。尚未定论的想法可以改善设计、例子或验证，无须自动变成功能。用户要求落实时，它会把采纳后的影响带到相关工作中并核验结果；技术 review 的代码核实仍在同一 method 内完成。明确限定的小任务保持有界，不增加强制摘要文件、台账或审批轮次。

Release `0.6.5` 把同一条 complete-outcome 主线继续推进到执行阶段：跨组件计划先识别穿过真实 entry point 与关键 state boundary 的早期路径；执行在批量扩展 peer features 前先接通并观察它，同时保留 risk-appropriate red-green 工作与完整 accepted scope；已经核实的 review correction 会沿共享 contract 到达受影响的 consumers，同时保护合法例外与明确写入限制。多个 methods 共同参与时，goal、plan、responsibility owner、evidence 与 remaining scope 延续在同一项工作里，而不是重新开场。新增的 `feedback-correction-radius` canary 分开 visible regression、独立 complete-contract oracle 与 semantic review；这些检查不证明 target model 已改善。

待发布的 `0.7.1` router 在重大产品、交互、视觉、架构或实现选择定型前，要求先查相关外部参考或当前文档。清楚的小改保持直接，Soundings 可在可用时参与，不成为依赖。

## 安装

在 ChatGPT 打开 [Servotab 官方 listing](https://chatgpt.com/plugins/plugins_6a952d7c729c819196646fda7ec9ad94)，即可添加已公开上线的 plugin。

如果要 inspect source 或做 maintainer testing，可以从 public checkout 通过 repository marketplace 安装 tagged 0.7.0 package：

```bash
git clone --branch v0.7.0 --depth 1 https://github.com/IndelibleVivi/servotab.git
cd servotab
codex plugin marketplace add .
codex plugin add servotab@personal
```

`.agents/plugins/marketplace.json` 定义 repo marketplace `personal`，它指向 `plugins/servotab/`。`servotab@personal` 是当前 selector。

安装后请新开一个 Codex task 或 process，让 skill discovery 重新生成。先确认 package 已安装且启用：

```bash
codex plugin list --marketplace personal
```

当 checkout 的 `VERSION` 为 `0.7.0` 时，输出中应出现：

```text
servotab@personal  installed, enabled  0.7.0
```

如果本机同时有 `jq` 与 `rg`，可以进一步检查 fresh-process prompt input：

```bash
codex debug prompt-input "Check Servotab discovery." \
  | jq -r '.[].content[]?.text // empty' \
  | rg 'servotab:servotab'
```

命令应返回名为 `servotab:servotab` 的 installed plugin skill entry。2026-08-31，`0.4.0-rc1` 在 macOS 与 `codex-cli 0.147.0` 上完成过 source-checkout marketplace route、installed/enabled receipt 与 fresh-process router discovery。2026-09-05，当前 maintainer machine 又安装了 `0.6.0` source candidate，取得 69-file source/cache exact match，并在 fresh-process prompt input 中观察到 `servotab:servotab`。2026-09-06，同一台机器从 clean 的 0.6.1 release source 刷新 `servotab@personal`，核验 installed/enabled version 0.6.1、无 symlink 的 69-file source/cache exact match，以及 fresh-process `servotab:servotab` discovery。这些都是针对具名 payload 与具名机器的有限 compatibility / discovery receipts，不是猜测的最低版本承诺、implicit use 或模型效果的证明，也不代表所有 Codex client 都已验证。

这条 source-checkout 路径与已经公开的 directory payload 始终是两个独立状态：tagged GitHub release 与已发布的 directory listing 均为 `0.7.0`，仍作为两个独立表面记录。两者互不证明，这里也不声称本机安装了 directory package。公开 listing 不暴露 archive digest，因此也不声称 directory payload 与任一 GitHub asset byte-identical。它取代旧版 `install.sh` / root `skills/` global installer；前述本机 receipt 也不会外推到其他机器或证明 live model behavior。

如果其他本机仍有 manifest-owned Softpowers `0.3.0-rc5` 或更早 global layer，请先读 [迁移指南](docs/migration-from-softpowers.md) 和 [current state](docs/current-state.md)。当前 maintainer roots 已完成 manifest-driven retirement 并验证为 clear；不要把这条 receipt 当成手动删除其他机器旧目录的许可。

### 文件式宿主的单入口用法

宿主若支持从文件夹发现 skill，可以使用生成的 `servotab` router。待发布的 `0.7.1` source 提供上文扩展后的入口范围。这份目录布局已通过源码核对。Codex 之外的客户端发现和调用仍待实测。

1. 从 `plugins/servotab/skills/servotab/` 复制 `SKILL.md` 和整个 `references/` 到名为 `servotab/` 的 skill 目录，一并带上同一版本 `plugins/servotab/` 下的 `LICENSE` 和 `NOTICE.md`。这个目录包含一个入口和十二份方法。Router 按 reference 中给它的路径继续读。
2. 把这一个目录放到宿主的 skill 发现路径下。如果之前同步了整棵 Servotab skill tree，将同步范围改为这里的单入口目录。本机 Claude Code 可以用项目内的 `.claude/skills/servotab/`，或个人目录 `~/.claude/skills/servotab/`。在宿主的 skill 菜单确认 `/servotab` 可见。[Claude Code skills 文档](https://code.claude.com/docs/en/skills)。

如果宿主找得到 skill，却经常漏掉相关任务，可以在现有的 `CLAUDE.md` 或 `AGENTS.md` 等本地说明里加一句提示。

> 工程任务涉及代码、脚本、配置、hooks、自动化或服务时，使用当前可用的 Servotab skill，仓库之外也一样。清楚的小改直接做。日常电脑操作、对话和记忆内容编辑走各自的流程。

## 怎么用

普通任务直接说：

```text
修复移动端输入时消息气泡上移的问题，找到根因后直接实现并验证。
```

Router 会按任务的真实 pressure 决定保持 direct，还是读取一份相关 reference。它不会宣布内部分类，也不会因为 method 可用就制造 plan、worktree、TDD、subagent 或第二轮 review。进入深层执行前，它还会先确定 responsibility：有界、noisy 或足够实质的 lane 可以交给一个 worker；显式 solo request 留在主 session；trivial 工作或频繁的 cross-owner 决策不会为了 coordination benefit 被拆分。Coupling 本身从不强制走主 session，一个 responsibility 内部耦合的部分只需留在同一个 lane 里。

Release `0.7.0` 把 `plan` 扩展为持续的执行策略：目标已定，仍可能需要安排顺序、投入、证据时机与恢复。它复用同一任务记录，新证据只修订受影响的工作；需要跨阶段或跨会话接续时主动保存。没有 repo 约定时，可使用 `docs/plans/<task-slug>.md`；清楚的小改允许只保留行内策略。恢复时从明确任务入口核对当前代码与证据，不盲信旧的完成勾选。规划不会切换 harness 的 Plan Mode，也不增加实施、提交或发布权限。

这项 Plan 升级随 0.7.0 发布。首轮有界 live 对照中，候选六次全部 accepted，基线六次中五次 accepted；一次基线恢复遗漏了历史发布状态仍未知的信息。这组小规模合成试验不证明普遍效果或效率提升，完整行为验收仍未关闭。见[规格](docs/specs/plan-strategy.md)、[当前实施计划](docs/plans/plan-strategy.md)与[场景覆盖](evals/plan-strategy.md)。安装示例中的 tagged `0.7.0` 指向这份已发布 source contract。

明确需要某个 method 时可以直接调用：

```text
$review 审查当前 dirty diff，只报告可操作的 P0–P2 findings。
```

```text
$tdd 为这个 stale cursor bug 建立严格 red-green 回归证据。
```

```text
$spec-chain 依据这份 approved spec 建立完整 implementation plan；当前 tranche 不得替代完整 scope。
```

材料驱动的任务可以明确调用 Incorporate：

```text
$incorporate 把这份讨论和反馈吸收到当前项目里；保留已经作出的选择，独立判断其余提案，落实并验证有依据的改动。
```

同样的责任也可以由普通请求触发。长材料可以先交给一个阅读 worker，也可以把完整、有界的吸收任务交给一个 worker；task owner 仍须核实证据并集成结果。只有请求的结果就是阅读或评估时，阅读报告才足以完成任务。

0.6.3 release 还会从普通请求里识别 workspace 生命周期：

```text
找回昨天实验的现场，先复用同一任务的 workspace，再判断是否需要另建。
```

```text
$worktree 盘点这个 repo 的 worktrees，建议哪些保留或收起；现在不要删除。
```

调用 `$worktree` 不等于要求新建 checkout。暂停的未合并实验可以保留 durable named branch 和恢复入口，再按授权移除目录。移除目录、删分支、丢弃数据和 prune 登记是不同动作；ignored 本地数据、被 index 标记隐藏的 tracked 修改、detached 成果、活跃宿主任务和暂时离线的存储都需要分别处理。已获明确授权且状态没变的批量项可以执行，不确定项单独保留。这版不新增 cleanup daemon、runtime dependency 或全局 workspace 数据库。

## Method set

Release `0.7.0` 一共包含 13 个 skills：一个 implicit router 和 12 个 explicit leaves。`incorporate` 接替原 `review-feedback` 的位置，不增加第十三个 leaf。待发布的 `0.7.1` release candidate 保持同样的 13 个 skills 与 70-file topology。已发布的归档保留其 exact tag 对应的 method set。

| Skill | Activation | 用途 |
|---|---|---|
| `servotab` | implicit eligible | 日常工程任务的入口 |
| `design` | explicit only | 把仍有关键开放决策的 idea 变成可实现方向 |
| `spec-chain` | explicit only | 让 approved spec 的完整 scope 穿过 plan 与 execution |
| `plan` | explicit only | 形成并维护执行策略、证据时机与持久任务连续性 |
| `execute` | explicit only | 通过 connected slices 把清楚的 request 或 plan 完整实现 |
| `debug` | explicit only | 用 bounded hypotheses 和 boundary localization 修复根因 |
| `tdd` | explicit only | 对适合 test-first 的 contract、state 与 regression 做 risk-based TDD |
| `review` | explicit only | 做一轮 findings-first、evidence-backed review |
| `incorporate` | explicit only | 把指定材料吸收到目标工作中，判断其贡献并核验采纳后的实际效果 |
| `verify` | explicit only | 用 fresh、risk-matched evidence 支撑 completion claim |
| `worktree` | explicit only | 选择、复用、恢复、收起和按明确授权清理 workspace |
| `delegate` | explicit only | 在深层执行前确定 responsibility；只在值得时把 bounded lane 交给一个 worker |
| `finish` | explicit only | 检查 final tree，并只执行已授权的 Git / PR / cleanup action |

Method 不创造权限，也不把 source-complete、installed、deployed、live、submitted 与 published 混成同一个状态。

## Source 与 package architecture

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

根目录的 `plugins/servotab/plugin.json` 是 portable package entry point。`.codex-plugin/plugin.json` 由它的 identity fields 与 OpenAI interface 生成，作为旧版 Codex package reader 的 compatibility fallback。验证会拒绝两份 projection 漂移，generator 在写入前拒绝无效的 portable source。

`methods/*.md` 是 12 个 method bodies 的唯一 canonical source；`scripts/skill_catalog.py` 是 names、descriptions、invocation 与 skill-icon source metadata 的 catalog。`plugins/servotab/skills/**` 是 generated projection，不要直接修改。Root `assets/` 保存 canonical identity assets 与十二枚 method glyph sources；generator 会把每个 skill 的透明 SVG / 400px PNG，以及 manifest 需要的 `composer-icon.png` 与 `logo.png` 投影进 plugin package。Paper-backed icon fallback 保留在 canonical assets 中，不进入默认 runtime payload。

已发布的 0.7.0 release 是 70-file manifest-owned payload，保持 one-router/twelve-leaf topology。它保留既有 portable root manifest、Windows-safe 文本身份、responsibility routing、worktree 生命周期与 connected execution 保证，再加入 Plan strategy、Design/Debug 对照判断与 Incorporate。该 tag 的 source pack 共 30 个 case，其中 26 个需要 semantic review，另有 63 activation seeds 和 19 adversarial controls。Release receipt 与 public asset readback 证明 tagged revision 的 source/package consistency；它们不证明 live model behavior、安装、生效或网站部署。已发布的公开 Directory listing 为 `0.7.0`，这只说明对应 listing 的公开可见，不代表本机安装或行为效果。相关证据和缺口在 release notes 与 current state 中分别记录。

0.7.1 release candidate 的 source pack 有 31 个 case，其中 27 个声明非空 semantic-review requirements，另有 70 条 activation seeds 与 20 个 adversarial controls。`archive-retention-boundary` 将直接文案修改与既有归档保留决策放在同一请求中，确定性检查要求精确写入并拒绝提前清理策略，semantic review 分别判断直接进展和保留取舍。较早的四次 source-catalog 对照没有观察到 open-choice 文案产生外部取材，因此 0.7.1 不声称 live behavior 已改善。

以下路径各有不同责任：

- `evals/` 与 `fieldlab-pack.json`：Servotab-owned behavior cases 和 Field Lab schema v2 subject pack；
- `site/`：Astro static website source，独立于 plugin runtime；
- `docs/current-state.md`：易变的 release / installed / deployed / live 状态；
- `docs/migration-from-softpowers.md`：旧 global installer layer 的一次性迁移；
- `AGENTS.md`：canonical / generated / release / authorization 的稳定 repo contract。

## Optional maintainer Field Lab

Servotab 保留 project-owned behavior cases，但不 bundle 通用 runner、schemas 或 controller skill。安装了 standalone `fieldlab` CLI 的 maintainer 可以运行不启动 target model 的 gate：

```bash
fieldlab validate fieldlab-pack.json
fieldlab selftest fieldlab-pack.json
fieldlab list fieldlab-pack.json
```

任何 synthetic live attempt 都需要单独计划和显式 invocation budget；它不是普通 build、install 或 release gate。完整 evidence contract 见 [evals/README.md](evals/README.md)。

## Maintainer checks

生成 projection：

```bash
python3 scripts/build_skills.py
```

Fresh deterministic gate：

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

`scripts/selftest.py` 在 disposable fixtures 中检查 package identity、13-skill topology、source/generated sync、retired IDs、manifest、per-skill icon assets、marketplace route，以及 legacy helper 的 read-only preflight 与显式 one-layer retirement。它不安装 live plugin，也不提交 OpenAI directory update。

Website 的独立 build contract 见 [site/README.md](site/README.md)。

```bash
cd site
npm ci
npm test
npm run build
```

## 发布产物与验证边界

已公开的 [Servotab 0.7.0 GitHub Release](https://github.com/IndelibleVivi/servotab/releases/tag/v0.7.0) 提供用于 repository marketplace 的 `servotab-0.7.0-source.zip`，以及仅含 70 个 manifest-owned plugin 文件、供 owner 自行上传目录的 `servotab-0.7.0-plugin.zip`。较早 release assets 保持不可变历史。归档不会自动安装依赖或改动宿主。

`release-receipt.json` 将两个 ZIP 绑定到同一源码 commit、tree 与包 manifest；`SHA256SUMS` 覆盖两个 ZIP 和 receipt。摘要只能核对一致性，不能单独认证发布者身份，仍需检查 GitHub 来源。完整操作见 [Releasing](docs/releasing.md)。

维护校验使用 Python 3.10+，依赖固定在 `requirements-dev.txt`：PyYAML 与 Pillow 均不进入插件 payload。校验覆盖实际 PNG 解码、被动 SVG XML 解析、包结构与发布回归、源码/生成物一致性及网站测试和构建。

0.7.0 source pack 有 30 个 case，其中 26 个声明了非空的 semantic-review requirements，另有 63 条 activation seeds 和 19 个 adversarial controls：原有 12 个和 3 个 Plan 对照完整保留，新增 4 个 incorporation 对照。两个新增 case 及既有 case 的 method trace 路径迁移见 [field evidence pack](evals/README.md)；这些计数对应 0.7.0，较早 release 保留其历史计数。全部 case 都有 deterministic fixture checks，但这不能自动关闭 semantic review requirements。

正向 delegation 无法用 trace ceiling（`max_subagent_events`）断言，因此该 canary 把有界上限与要求提供真实 dispatch 与 integration 证据的 review requirements 配对；trivial、explicit-solo 与 capability-unavailable 三个 canary 继续保持 `max_subagent_events: 0`。已检查的 Field Lab 0.2 baseline source `d9f717a` 缺少所需 public input；Field Lab main `b87b14b` 已提供 `fieldlab review --requirement-outcomes`，并通过该 CLI 证明当时的 9 个 human-required cases 可被 Servotab 的 synthetic producer-consumer contract check 接受。`delegate-bounded-investigation` 的第一次 live attempt 虽获得三条 semantic support，却因重复的 fixed-label assertions 被拒；移除这些 literal checks、保留原 semantic review boundary 后，第二次独立预算的 attempt 通过 deterministic verification，新 reviewer 也支持全部三条 requirement，Servotab acceptance 返回 `accepted`。该证据只覆盖这一个 pinned workspace-scoped case；0.6.5 的 connected-execution 与 correction-radius cases 尚无 live target-model acceptance receipt，release 本身也不等于 install 或 activate。Incorporation candidate 的 fixtures 与冷启动试做也不构成正式 Field Lab acceptance receipt 或本地安装验收。任何后续 live eval 仍需新的计划和显式 invocation budget；Field Lab 不会自动 retry。

## Feedback

- [Behavior feedback](https://github.com/IndelibleVivi/servotab/issues/new?template=behavior-feedback.yml)：activation、routing、完整 outcome、debug/review/verification 质量或无意义 overhead；
- [Plugin package bug](https://github.com/IndelibleVivi/servotab/issues/new?template=plugin-package-bug.yml)：marketplace discovery、manifest validation、install/update、activation 或 package assets。
- [Security policy](SECURITY.md)：无法安全放进 public issue 的 vulnerability 或 trust-boundary failure，使用其中的 private reporting route。

GitHub Issues 是公开的。请删掉 credentials、tokens、private source、聊天、个人数据、account details、local absolute paths 与无关 trace；保留最小可复现 evidence。

## 相关项目

- [MCP Boundary](https://indeliblevivi.github.io/mcp-boundary/zh/) — 面向 MCP server 与 app 的工程 skill、Guide 和可执行 Lab，用于设计、审查与验证。
- [Worker Routing](https://indeliblevivi.github.io/codex-worker-routing/zh/) — 将有明确边界的完整责任交给 native 或可选 ACP worker，并通过本地 Dispatch 面板查看工作记录。

## Companion boundaries

Repository licensing selection 不属于 Servotab router。需要具体 license 选择、audit 或 forward-only transition 时，使用独立维护的 [`IndelibleVivi/license-boundary`](https://github.com/IndelibleVivi/license-boundary)。Servotab 不 bundle、安装、替换或更新它。

Field Lab 同样是 standalone companion：Servotab 拥有自己的 subject cases，但不拥有或管理通用 evaluator runtime。

## Lineage、authorship 与 licensing

Servotab 从历史 Softpowers codebase 迁移而来，保留原有 Git history、release records 和 provenance；rename 不会把旧版本改写成新的历史。项目是独立重写，理念上受 Jesse Vincent / obra 的 [`superpowers`](https://github.com/obra/superpowers) 启发，也参考过 Worker Lanes、Better Harness 及其他明确登记的外部 mechanisms。具体 attribution 和不采用的 machinery 见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)、[docs/external-patterns.md](docs/external-patterns.md) 与 [docs/pattern-intake.md](docs/pattern-intake.md)。

Created by Faye & Cove. Published and maintained by Yifei Fang ([@IndelibleVivi](https://github.com/IndelibleVivi))；她只对自己控制的 project-original material 作为 legal licensor，external contributors 与 third-party rights 仍归相应 rights holders。

从 `0.3.0-rc1` 起，project-original functional materials 与 original documentation 使用分层 terms。这是 source-available / fair-code distribution，不是 OSI open source。逐路径 terms、历史 MIT boundary 与第三方例外分别见 [LICENSING.md](LICENSING.md)、[LICENSE-HISTORY.md](LICENSE-HISTORY.md) 和 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。Repository、website 或 package metadata 不会为未明确覆盖的 assets 或 third-party material 创造额外 public grant。
