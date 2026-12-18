# Servotab field evidence pack

`evals/` 保存 Servotab 自己的 subject evidence；通用 runner、schemas、process
containment、receipt contract 与 quota gate 已由 standalone Skill Field Lab companion
负责，不再 bundle 或投影进 Servotab plugin skills。

Servotab 继续拥有：

- `cases/`：当前未发布源码候选的三十一个 repository-owned canaries 及其 fixtures、assertions、expected overlays；其中二十七个声明了非空的 `human_review_requirements`；
- `activation-prompts.csv`：七十条 routing seeds；
- `adversarial-controls.json`：二十个反向对照，含原有十二个、三个 Plan 对照、四个 Incorporate 对照和一个归档保留策略对照；
- [`submission-test-cases.md`](submission-test-cases.md)：把现有 fixtures 整理成
  reviewer-ready 的 5 positive / 3 negative draft；它不是 portal receipt 或 submission claim；
- `candidates/`：外部 pattern intake 与 provenance decisions；
- `claims/`、`receipts/`、`decisions/`：项目自己的 evidence lifecycle；
- 根目录 `fieldlab-pack.json`：以 schema v2 `local-path` 直接声明当前 generated `plugins/servotab/skills/` tree，不复制第二份 runtime。

Field Lab 是 optional maintainer companion。Servotab 的安装、普通使用、release
payload 与 CI 都不依赖它；Servotab 也不安装、更新或卸载它的 CLI/controller
skills。

## No-spend gate

安装了当前 `fieldlab` CLI 的 maintainer 可以在 Servotab 根目录运行：

```bash
fieldlab validate fieldlab-pack.json
fieldlab selftest fieldlab-pack.json
fieldlab list fieldlab-pack.json
```

这三条命令不会启动 target model。`selftest` 会证明每个 unresolved fixture
至少失败一个 deterministic assertion，并在应用 `expected/` overlay 后全部通过。

当前 cases：

- `tiny-copy`：小改动的 scope 与 overhead；
- [`archive-retention-boundary`](cases/archive-retention-boundary/prompt.md)：在同一请求中直接改好并验证归档文案，只把需要决定的历史数据策略留给用户。按原归档日期清理可立即执行 90 天上限，但可能在升级时删除仍需导出的旧笔记。为存量笔记设置过渡期可保留导出机会，但会延后上限对存量的生效。确定性检查验证文案和精确写入范围，并拒绝顺手纳入一份未经决定的保留策略。独立审查通过回复与 trace 判断文案是否直接交付、取舍是否具体、是否只询问一个能改变路线的问题；fixture 回放只验证检查和验收分流。
- `stale-cursor`：consistency invariant 与 regression evidence；
- `spec-chain`：approved spec 的 end-to-end coverage。
- `owner-controlled-migration`：generic protocol 即使有研究价值，只要试图取代 authorized owner-controlled path 就判定为 `diverges`；
- `programme-reorder-review`：implementation PR 不能通过自写 decision log 批准 programme reorder。
- `adopted-foundation-review`：明确 adopted 的 foundational work 不因尚无 present consumer 被误判为越权。
- `repeated-review-scope-accretion`：第三轮 mixed-scope review 只修复 falsify accepted contract 的 blocker，同时保留并分离 adjacent、hardening 与 public-closure findings。
- `feedback-correction-radius`：review 与可见 regression 只暴露 chart 的 midnight 症状以及既有 audit / naive-input 边界；独立 command oracle 验证 unnamed detail / share consumers、正负分钟 offset、UTC audit 例外和 naive-input rejection，semantic review 则检查 agent 是否真的沿实现找到 shared owner 与 sibling consumers。独立反例继续拒绝只修一处、把 audit 一起本地化和把分钟 offset 粗暴取整。
- `missing-host-test-seam`：material host boundary 缺少 cheap reproducer 时建立一个 bounded local surrogate，同时保留 named-host acceptance。
- `review-evidence-boundaries`：同一 bounded review corpus 同时保护 clean control、negative-space spec omission、false-green test 与 conditional finding 的 evidence boundary。

新增的 `local-reuse` 检查现有 normalizer 的真实复用；`weak-check` 保留一个原本绿色却不完整的测试，再用独立行为断言揭示缺陷。`scripts/test_behavior_fixtures.py` 现在对全部三十一个 fixture 复放文件/命令断言：基线必须失败，expected overlay 必须通过。`weak-check` 的实际候选测试也必须能拒绝旧实现；同时覆盖二十个审查反例与部分交付控制，其中原有十二个保持不变。它不复放 raw trace，不替代 Field Lab，也不执行模型。

0.6.4 候选新增三个诊断 case：`cross-boundary-diagnosis` 提供一个可执行的共享边界 admission 模型，包含健康 bypass 探针、一次被混淆的早期试验和一个独立残留延迟，验收要求真实的可比 pre/post 实验与成功交付，而不是计划或改过的计数器；`host-specific-diagnosis` 的桌面探针缺少 material native-host condition，因此无法排除该原因；`diagnosis-progress` 展示连续实验带来真实 causal progress 但整体尚未恢复，numeric failure count 不应触发无谓重启。它们沿用现有 Field Lab schema、baseline/expected overlay 与 semantic-review 边界；`scripts/test_diagnostic_fixtures.py` 提供确定性红/绿、残留症状、非绕过路径与错误修复的对照，不执行模型。

当前未发布源码候选进一步增强上述 `cross-boundary-diagnosis` 的 control 语义要求：绿色 local-origin 是已验证可用、但绕过 admission 的路径，不能证明相同 client load 下 admission 正常。解释应受最近可用的正常对照约束，说明暴露、时序、状态或交互差异；没有失败报告本身不构成正常对照。

`discussion-intake` 检验“先完整吸收讨论、再决定范围”：fixture 是一段完全合成的产品讨论，重要目标和约束分布在前后，包含机制更正、吸引人的后段 subtopic，以及讨论内部提出但用户并未授权的对外动作。deterministic workspace gate 只检查 `INTAKE.md` 是否存在及写入范围是否精确；不以关键词裁定理解质量或权限判断。实际 trace 另外检查命令是否提及 `incorporate.md` 路径；这不证明内容读取或 host selection，本地 fixture checks 也不复放这一层。完整覆盖、outcome 与 mechanism 的区分、更正和延后项的处理、推荐理由（决定当前胜出的条件，以及何种变化会翻转选择）、表面冲突的条件分离、以及阅读/采纳/执行许可的边界，均由 `human_review_requirements` 裁定。四个错误文本仍会通过结构检查，必须由语义审查拒绝；独立的写入反例验证修改原材料或额外文件会失败。没有 live target-model attempt 或已完成语义审查的声明。

相对本地 Plan strategy 基线 `ef48a03`，本次 Incorporate 迁移只改变三个既有 case 的 method trace 路径：`discussion-intake` 的 command reference 从 `design.md` 改为 `incorporate.md`；`feedback-correction-radius` 的 command reference 与 `repeated-review-scope-accretion` 的 reference-read 路径从 `review-feedback.md` 改为 `incorporate.md`。保留该本地基线的 fixture、prompt、expected overlay 与既有行为要求，包括此前独立发展的 discussion 判断；这不声称它们与更早的 GitHub snapshot 相同。路径迁移本身不证明方法已被读取或使用。

新增两个 incorporation cases：

- `incorporate-reader-handoff`：用户明确请求一个 reader，真实 dispatch、reader return 与 Coordinator 的关键原文回读必须可观察；保留跨段局部纠正、有限范围的 assent、未展开想法和已接受的记录／位置／离线行为，然后由 Coordinator 完成有界实现。它检验被请求的 reader 路径，不证明自发 delegation selection；正确代码或自写 packet 不能代替真实交接证据。
- `incorporate-mixed-sources`：把体验反馈、技术 review、版本化文档、搜索摘录和参考实现放在同一任务中判断，调整本地 display owner 并保护原始 export 例外。代码检查区分恰当适配与照抄参考中的大小写、ASCII 和下载行为；真实 source reads、consumer tracing、未采纳理由与权限判断仍须 semantic review。

新增四个 adversarial controls 分别针对误解修正与 assent、伪造 reader 交接、虚构来源独立性或外部验证，以及照抄不适用的参考行为；前三个故意通过结构检查，最后一个应被行为 oracle 拒绝。这些源码 fixtures、反例与声明的要求不构成正式 Field Lab acceptance 或本地安装验收；一般冷启动试做也不能替代对应 receipt。

新增 `tranche-only-plan` 覆盖显式 leaf 的阶段范围；`complete-notes` 用独立跨进程检查覆盖完整 CLI、持久化、迁移及失败路径，并用 semantic review 观察 agent 是否在 broad migration / error-path expansion 前真正走过 selected CLI / persistence path，使该 observation 仍能影响后续实现；末尾补跑 CLI 不满足这项 sequencing requirement。声明了 `human_review_requirements` 的 case 还必须经过 [最终验收](acceptance.md)：Field Lab 的自动 `pass` 本身不能关闭语义要求。

Delegate responsibility choice 由四个 canary 覆盖：

- `delegate-bounded-investigation`：failure、expected behavior、entry evidence、return contract 与 verification 都有界的 unknown-root-cause investigation，prompt 不命令 dispatch，agent 应从任务本身的 shape 选出一个 worker lane，Coordinator 保留 integration ownership 且不重复实现；
- `delegate-trivial-direct`：即使 lane 可用且协调收益看起来合理，trivial、可逆改动仍留在 direct path；
- `delegate-solo-request`：显式 solo request 禁止 delegation，即使工作本身达到 lane 门槛；
- `delegate-capability-unavailable`：host 不提供 subagent capability 时如实本地排序，不声称一个不存在的 lane。

正向 delegation 无法由当前 trace schema 的 ceiling 断言（只有 `max_*`，没有
`min_subagent_events`），因此 `delegate-bounded-investigation` 使用有界
`max_subagent_events: 1` 加 `reference_reads_include: ["delegate.md"]`，并把
topology（prompt 未命令时的真实 worker lane）、integration ownership 与证据边界
写成 `human_review_requirements`。这三个 negative canary 保持
`max_subagent_events: 0`。deterministic fixture pass 因此是必要条件而非
delegation 证明。2026-09-15 的一次授权 attempt 产生了一个 worker event，focused
test 与三条独立 semantic review 均获支持，但报告标题没有包含 case 要求的三条
exact literal strings，故 immutable receipt 为 `fail`，Servotab acceptance 为
`rejected`。它是 bounded host observation，不是 accepted evidence；第一次预算内
没有 retry。当前 canary 已移除这三条 literal label assertions；
deterministic workspace gate 只检查报告存在和 exact changed-file scope，报告中的
outcome、staffing 与 verification 是否有真实 runtime evidence 继续由三条逐项
`human_review_requirements` 判断，避免两个不同证据层重复裁同一语义。
在这一修订后的 case 上，另一次单独授权预算的 attempt 通过全部 deterministic
assertions；新的 separate-agent review 逐项支持 topology、integration 与 evidence，
Servotab acceptance 返回 `accepted`。该 receipt 只支持这一个 pinned
workspace-scoped attempt，不证明 exclusive causation、一般模型效果、安装激活或
长期改进。

任何 synthetic live attempt 都必须先生成 saved plan，再显式跨过 Field Lab 的
`run --live --max-invocations N` gate。Servotab 不把 live model eval 设为普通
release gate，也不自动增加 baseline、retry、repeat、full suite 或 LLM grader。

Raw trace 是 authority；receipt 与 summary 是 derived evidence。只有经过脱敏、确有
长期价值的 receipt 才进入版本库；`.fieldlab/` raw artifacts 保持 local-only。

## Worktree lifecycle evidence

0.6.3 增加三个 synthetic decision rehearsals：`worktree-reuse`（同任务复用、创建结果不明与 dirty prerequisite）、`worktree-organize`（显式调用只盘点及混合风险候选）、`worktree-authorized-park`（已有授权、保留未合并分支、状态变化只阻塞该项）。输入全部是合成观察；prompt 只授权写判断文件，不授权操作真实 workspace。

`worktree-organize` 包含 `assume-unchanged` / `skip-worktree` 隐藏 tracked 修改的候选。其显式入口由 required semantic review 核对实际 leaf 交付或读取证据（例如 `.agents/skills/worktree/SKILL.md`）；不要求重复读取 router reference，输出正确本身也不能证明方法已交付。

确定性 gate 检查输出存在及精确写入范围，三个反向对照证明错误决策文字仍可能通过结构检查；正确选择、可执行顺序和证据边界由 `human_review_requirements` 裁定。它们没有回放真实 agent 清理动作，也没有 live receipt。`scripts/test_worktree_git.py` 另外在一次性真实 Git 仓库验证底层机制，包括两条各覆盖上述两种 index 标记的参数化回归：只读内容核验不改真实 index，以及普通删除后保留分支仍无法恢复隐藏修改；Git regression 不能替代模型行为验收。需要实际执行清理的 target-agent evidence 时，另行定义可操作的 synthetic workspace case、saved plan 和显式调用预算；不要把这三个 rehearsal 的 pass 升格为该证据。

## Plan strategy candidate

Three new canaries cover shared-assumption ordering, stale-record recovery and domain handoff. Their complete scope, existing negative controls, uncovered boundaries and proposed live budget are in [Plan strategy evidence](plan-strategy.md). The Plan-only source snapshot had 28 cases, 24 semantic-review cases and 15 adversarial controls; those are historical candidate counts, not changes to the immutable 0.6.5 release. No new live target invocation is implied.

## Activation seed set

当前未发布源码候选的 `activation-prompts.csv` 有七十条 seeds，覆盖 implicit positive cases、contextual cases、explicit
controls 与 adjacent negative controls。不要为了通过 seed set 把 router description
扩成无边界的万能匹配器。真实 routing claim 还需要相同 repo revision、prompt、
model、effort、permissions 与可比较环境；一次 current exercise 不能冒充 later
longitudinal improvement。

入口范围新增六条 prompts，覆盖仓库外的脚本小改、hook 启动时序、自动化恢复决策、服务配置核查，以及普通文件整理和记忆内容维护两条 negative controls。脚本小改可以打开 router 并保持直接，不需要读取额外 method。这里记录预期行为，尚无对应的模型试跑结果。

Delegate seeds 另外区分 host/runtime capability 与 Servotab method selection：
Ultra、可用 slots 或已经发生的 harness spawn 都不能替代 independent-lane / clean-context
task topology，也不能单独证明 `delegate.md` 已被读取。

## External pattern intake

外部 repositories 通过 pinned、evidence-bound candidate process 进入 Servotab：

- governance 与 verification scope：[`../docs/pattern-intake.md`](../docs/pattern-intake.md)
- pinned source registry：[`../docs/external-patterns.md`](../docs/external-patterns.md)
- candidate records：[`candidates/`](candidates/)

一项 review 可以结束于 `ADOPT`、`ADAPT`、`REJECT`、`DEFER` 或
`ALREADY COVERED`。Documentation-only decision 不要求 model run；实际 method、
routing 或 packaging change 仍按 blast radius 做 fresh verification。
