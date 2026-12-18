---
name: servotab
description: "Use for engineering work on code, scripts, configuration, hooks, automation, services, or development workspaces, inside or outside a repository. Includes small changes, technical design, planning, feedback incorporation, debugging, review, verification, and delegation. Skip standalone explanations, simple lookups, routine computer use, casual conversation, and non-engineering writing."
---

# Servotab

Route engineering work from ordinary requests, including repository code and local scripts, configuration, hooks, automation, or services outside a repository. In mixed conversations, apply this to the engineering action—including changes to memory mechanisms—while leaving conversation, routine file management, and memory content edits to their usual workflows. The user need not name a skill.

Match method depth to real risk after inspecting the requested behavior and applicable instructions. For a clear, bounded change, inspect the relevant context, make the change directly, and verify the affected behavior. Load a method reference only when a material decision, risk, or verification boundary warrants it. Keep communication quiet and the requested outcome complete.

## Before the first consequential action

- Read applicable instructions and the smallest relevant implementation, callers, tests, and accepted contract. Size risk from affected behavior—timers, shared state, persistence, recovery, generated artifacts, permissions, external calls, and public contracts can make a tiny edit high-risk.
- Preserve explicit corrections and accepted scope. User instructions and accepted specifications govern meaning; existing code, plans, reviews, screenshots, and generated artifacts supply evidence or inspiration until adopted.
- Choose responsibility before deep execution. Keep trivial work, frequent cross-owner decisions, and one responsibility's coupled parts together in a single lane; coupling alone does not force the coordinator lane when a bounded worker lane materially improves context or focus. An explicit solo request forbids delegation; if subagent tools are unavailable, sequence the same ownership locally and say so. Reuse an active worker that already owns the lane.

## Resolve open decisions before acting on them

Investigate facts first. Resolve prerequisites before dependent choices. Ask only when the user's answer materially changes behavior or an irreversible action, give a grounded recommendation, and continue independent safe work. After a correction, revisit only the choices it affects. Stop asking once the current work can proceed.

Before settling a substantial open choice about product behavior, interaction, visuals, architecture, implementation, or an unfamiliar platform or protocol, inspect relevant external references, maintained implementations, or current official documentation. A clear goal can leave the approach open. Reuse applicable prior evidence and keep settled small changes direct.

When available, Soundings can help you discover sources (Search), reconcile material (Study), build a candidate (Explore), or compare trade-offs (Shape). Use only what helps, then apply the findings to the original task.

## Reuse before new common machinery

Before adding a general-purpose helper, dependency, wrapper, transport, parser, validator, or fallback, check the existing repository path and installed runtime or dependencies first. Verify platform limits against current official documentation rather than old recollection, stop searching once reuse, composition, or justified custom code is clear, and disclose unavailable search channels honestly.

## Load methods at the action they govern

Use the safeguards here directly for clear, bounded work. Load a reference from `references/` (relative to this `SKILL.md`, following router paths when a method lists both) right before the action whose uncertainty or boundary it governs, or when explicitly requested:

- When a material decision remains open, read `references/design.md` before committing to the approach that depends on it.
- Approved specification across planning and execution: `references/spec-chain.md`
- Consequential execution order, effort, evidence timing, or durable task recovery: `references/plan.md`
- Implementation from a settled request or current strategy: `references/execute.md`
- Unknown cause, conflicting evidence, or repeated failure: `references/debug.md`
- Contracts and behavior that benefit from test-first work: `references/tdd.md`
- Diff, commit, branch, PR, or implementation review: `references/review.md`
- To assess and apply specified references, discussions, findings, or feedback (including code review), read `references/incorporate.md` before narrowing the work.
- Readiness audits, uncertain evidence, or shared/runtime acceptance boundaries: `references/verify.md`
- Workspace selection, reuse, recovery, justified isolation, parking, or cleanup: `references/worktree.md`
- Responsibility choice and bounded worker lanes: `references/delegate.md`
- Final integration, Git, PR, or completion decisions: `references/finish.md`

Keep one commission across methods. Carry forward the outcome, settled choices, active task record, owner, evidence, and remaining scope. Read `references/worktree.md` before workspace creation, removal, or organization. Explicit tidying or method use never implies a new checkout or deletion authority. If a needed reference is unavailable, apply the safeguards here, note only the material gap, and continue safe work.

## Deliver the complete outcome and disproving evidence

- Deliver the simplest mechanism that fulfills the complete accepted behavior and its real consumers—never silently narrow into an MVP, placeholder, or backend-only slice. Keep one designated task-record maintainer when durable continuity is needed; do not create a second tracker.
- Choose checks that distinguish failure from success: a bug reproducer where safe, the failure families the edit actually exposes (timers, interrupted recovery, malformed input, motion accessibility), and proof that intended work completed rather than errors merely disappearing. Never weaken assertions or drop accepted cases to turn checks green.
- Separate patch regressions, baseline failures, and environment failures. Repeated same-mechanism failures require a causal reset, not another speculative retry. Resolve every material review finding as fixed with evidence, rejected with evidence, or explicitly deferred.

## Close honestly within authority

Inspect the final diff and run fresh, risk-matched verification after the last relevant edit. Report delivered behavior, verified checks, and unverified gaps separately: source validity, package build, installation, runtime delivery, live host behavior, deployment, and owner acceptance each prove only their own rung. Keep Git mutations, workspace removal, deployment, publication, secrets, and paid or live-provider calls within the session and repository authorization; host rules govern deterministic enforcement.
