#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

from runtime_validate import (
    ASSET_NAMES,
    COMPAT_PLUGIN_MANIFEST,
    PLUGIN_IDENTITY_FIELDS,
    load_portable_manifest,
)
from skill_catalog import METHODS, ROUTER, SKILL_ICON_SOURCES

ROOT = Path(__file__).resolve().parents[1]

ROUTER_BODY = """# Servotab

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
"""


def locations(root: Path) -> tuple[Path, Path, Path, Path]:
    plugin_root = root / "plugins" / "servotab"
    return (
        root / "methods",
        plugin_root / "skills",
        root / "skills",
        plugin_root / "assets",
    )


def quote(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def frontmatter(name: str, description: str) -> str:
    return f"---\nname: {name}\ndescription: {quote(description)}\n---\n\n"


def openai_yaml(entry: dict[str, object], *, implicit: bool) -> str:
    return (
        "interface:\n"
        f"  display_name: {quote(str(entry['display_name']))}\n"
        f"  short_description: {quote(str(entry['short_description']))}\n"
        f"  default_prompt: {quote(str(entry['default_prompt']))}\n"
        "  brand_color: \"#315EFB\"\n"
        "  icon_small: \"./assets/icon-400.png\"\n"
        "  icon_large: \"./assets/icon.svg\"\n"
        "policy:\n"
        f"  allow_implicit_invocation: {'true' if implicit else 'false'}\n"
    )


def canonical_generated_bytes(path: Path, data: bytes) -> bytes:
    """Return the canonical bytes used for generated text and assets."""
    if path.suffix.lower() == ".png":
        return data
    return data.replace(b"\r\n", b"\n")


def add_skill_icons(
    files: dict[Path, bytes],
    *,
    root: Path,
    skill_dir: Path,
    skill_name: str,
) -> None:
    sources = SKILL_ICON_SOURCES[skill_name]
    for source_kind, output_name in (("svg", "icon.svg"), ("png", "icon-400.png")):
        source = root / "assets" / sources[source_kind]
        files[skill_dir / "assets" / output_name] = canonical_generated_bytes(
            source, source.read_bytes()
        )


def expected_files(root: Path = ROOT) -> dict[Path, bytes]:
    methods_dir, skills_dir, _, _ = locations(root)
    portable = load_portable_manifest(root, asset_root=root)
    compatibility = {field: portable[field] for field in PLUGIN_IDENTITY_FIELDS}
    compatibility["skills"] = "./skills/"
    compatibility["interface"] = portable["extensions"]["com.openai"]["interface"]
    files = {
        root / COMPAT_PLUGIN_MANIFEST: (
            json.dumps(compatibility, ensure_ascii=False, indent=2) + "\n"
        ).encode("utf-8"),
    }
    router_dir = skills_dir / str(ROUTER["name"])
    files[router_dir / "SKILL.md"] = (
        frontmatter(str(ROUTER["name"]), str(ROUTER["description"])) + ROUTER_BODY
    ).encode("utf-8")
    files[router_dir / "agents" / "openai.yaml"] = openai_yaml(
        ROUTER, implicit=True
    ).encode("utf-8")
    add_skill_icons(
        files,
        root=root,
        skill_dir=router_dir,
        skill_name=str(ROUTER["name"]),
    )

    for entry in METHODS:
        method_name = str(entry["method"])
        method_path = methods_dir / f"{method_name}.md"
        method_body = method_path.read_text(encoding="utf-8")
        if not method_body.endswith("\n"):
            method_body += "\n"
        if entry.get("router_reference", True):
            files[router_dir / "references" / f"{method_name}.md"] = method_body.encode(
                "utf-8"
            )

        skill_dir = skills_dir / str(entry["skill"])
        files[skill_dir / "SKILL.md"] = (
            frontmatter(str(entry["skill"]), str(entry["description"])) + method_body
        ).encode("utf-8")
        files[skill_dir / "agents" / "openai.yaml"] = openai_yaml(
            entry, implicit=bool(entry.get("implicit", False))
        ).encode("utf-8")
        add_skill_icons(
            files,
            root=root,
            skill_dir=skill_dir,
            skill_name=str(entry["skill"]),
        )
    return files


def symlink_errors(root: Path) -> list[str]:
    errors = []
    for name in ("assets", "methods", "plugins"):
        base = root / name
        if base.is_symlink():
            errors.append(f"source/generated tree must not contain symlinks: {name}")
            continue
        for path in base.rglob("*"):
            if path.is_symlink():
                errors.append(f"source/generated tree must not contain symlinks: {path.relative_to(root)}")
    return errors


def unowned_generated_paths(root: Path, expected: dict[Path, bytes]) -> list[str]:
    _, skills_dir, _, plugin_assets_dir = locations(root)
    owned = set(expected) | {plugin_assets_dir / name for name in ASSET_NAMES}
    directories = {parent for path in owned for parent in path.parents}
    errors = []
    for base in (skills_dir, plugin_assets_dir, (root / COMPAT_PLUGIN_MANIFEST).parent):
        for item in base.rglob("*"):
            if item.is_dir() and item in directories:
                continue
            if item.is_file() and item in owned:
                continue
            errors.append(f"unowned generated path requires explicit removal: {item.relative_to(root)}")
    return errors


def check(root: Path = ROOT) -> list[str]:
    _, _, legacy_skills_dir, plugin_assets_dir = locations(root)
    errors: list[str] = symlink_errors(root)
    if errors:
        return errors
    try:
        expected = expected_files(root)
    except FileNotFoundError as exc:
        return [f"missing canonical source: {exc.filename}"]
    except ValueError as exc:
        return [str(exc)]

    for path, content in expected.items():
        if not path.is_file():
            errors.append(f"missing generated file: {path.relative_to(root)}")
        elif canonical_generated_bytes(path, path.read_bytes()) != content:
            errors.append(f"generated file is stale: {path.relative_to(root)}")

    errors.extend(unowned_generated_paths(root, expected))

    if legacy_skills_dir.exists() or legacy_skills_dir.is_symlink():
        errors.append("retired root skills/ projection still exists")

    root_assets_dir = root / "assets"
    for name in ASSET_NAMES:
        source = root_assets_dir / name
        target = plugin_assets_dir / name
        if not source.is_file():
            errors.append(f"missing canonical asset: assets/{name}")
        elif not target.is_file():
            errors.append(f"missing plugin asset: plugins/servotab/assets/{name}")
        elif source.read_bytes() != target.read_bytes():
            errors.append(f"plugin asset is stale: plugins/servotab/assets/{name}")
    return errors


def write(root: Path = ROOT) -> None:
    _, _, legacy_skills_dir, plugin_assets_dir = locations(root)
    if legacy_skills_dir.exists() or legacy_skills_dir.is_symlink():
        raise FileExistsError(
            f"retired root skills/ projection still exists: {legacy_skills_dir}; "
            "remove it through the reviewed migration change, not the generator"
        )
    errors = symlink_errors(root)
    if errors:
        raise ValueError("; ".join(errors))
    expected = expected_files(root)
    errors = unowned_generated_paths(root, expected)
    if errors:
        raise ValueError("; ".join(errors))
    for path, content in expected.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)

    plugin_assets_dir.mkdir(parents=True, exist_ok=True)
    for name in ASSET_NAMES:
        source = root / "assets" / name
        if not source.is_file():
            raise FileNotFoundError(f"missing canonical asset: {source}")
        shutil.copyfile(source, plugin_assets_dir / name)

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate Servotab skills, assets, and the Codex compatibility manifest."
    )
    parser.add_argument("--check", action="store_true", help="Fail if generated files are stale")
    args = parser.parse_args()

    if args.check:
        errors = check()
        if errors:
            print("Servotab source/generated sync failed:", file=sys.stderr)
            for error in errors:
                print(f"- {error}", file=sys.stderr)
            return 1
        print("Servotab methods, plugin skills, assets, and compatibility manifest are in sync.")
        return 0

    try:
        write()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(
        f"Generated one implicit router, {len(METHODS)} explicit leaves, "
        f"{len(METHODS)} router references, {2 * (len(METHODS) + 1)} skill icon assets, "
        f"and {len(ASSET_NAMES)} plugin assets."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
