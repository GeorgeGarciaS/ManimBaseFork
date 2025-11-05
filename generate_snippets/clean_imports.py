#!/usr/bin/env python3
"""
Rewrite `from X import *` into explicit imports for only the used symbols.

Usage:
  python clean_imports.py --input <src_dir> --output <out_dir>
"""

import argparse
import ast
import os
from pathlib import Path
from typing import Iterable, List, Optional, Set, Tuple, Union


# ---------- Small utils ----------

def read_text_safe(p: Path) -> Optional[str]:
    try:
        return p.read_text(encoding="utf-8")
    except Exception:
        return None

def write_text(p: Path, text: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


# ---------- AST helpers ----------

def names_used_in_module(tree: ast.AST) -> Set[str]:
    """Names that appear in Load context anywhere in the file."""
    used: Set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load):
            used.add(node.id)
    return used

def parse_module(src_path: Path) -> Optional[ast.AST]:
    text = read_text_safe(src_path)
    if text is None:
        return None
    try:
        return ast.parse(text, filename=str(src_path))
    except SyntaxError:
        return None

def top_level_defs_and_all(module_path: Path) -> Tuple[Set[str], Optional[Set[str]]]:
    """
    Return (top_level_defs, __all__ if present else None).
    top_level_defs includes classes, functions, and simple Name assignments.
    """
    text = read_text_safe(module_path)
    if text is None:
        return set(), None
    try:
        tree = ast.parse(text, filename=str(module_path))
    except SyntaxError:
        return set(), None

    defs: Set[str] = set()
    explicit_all: Optional[Set[str]] = None

    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            defs.add(node.name)
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            # __all__ support
            target_ids: List[str] = []
            if isinstance(node, ast.Assign):
                for t in node.targets:
                    if isinstance(t, ast.Name):
                        target_ids.append(t.id)
            elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
                target_ids.append(node.target.id)

            # collect simple name assignment
            for tid in target_ids:
                if tid == "__all__":
                    # try to evaluate list/tuple of strings
                    try:
                        val = ast.literal_eval(node.value)  # type: ignore[attr-defined]
                        if isinstance(val, (list, tuple)) and all(isinstance(x, str) for x in val):
                            explicit_all = set(val)  # override exports to __all__
                    except Exception:
                        pass
                else:
                    defs.add(tid)

    return defs, explicit_all


# ---------- Module path resolver ----------

def resolve_import_target(current_file: Path, level: int, module: Optional[str]) -> Optional[Path]:
    """
    Resolve an ImportFrom target to a concrete file:
      - relative level N ascends N packages from current_file
      - module dotted path points to either .../path.py or .../path/__init__.py
    Returns a Path to a file if found, else None.
    """
    # Find the package root we should start from
    base = current_file.parent
    # Climb 'level' packages up (for relative imports). Level 0 = absolute (stay put).
    for _ in range(level or 0):
        base = base.parent

    # module may be None (e.g., "from . import *") -> points to package __init__.py
    parts = module.split(".") if module else []
    candidate_dir = base
    for part in parts:
        candidate_dir = candidate_dir / part

    # First try .../module.py (when module is given)
    if module:
        mod_file = candidate_dir.with_suffix(".py")
        if mod_file.exists() and mod_file.is_file():
            return mod_file

    # Then try package __init__.py
    pkg_init = candidate_dir / "__init__.py"
    if pkg_init.exists() and pkg_init.is_file():
        return pkg_init

    return None


# ---------- Core rewriting ----------

def expand_star_imports_in_text(text: str, src_path: Path) -> str:
    tree = ast.parse(text, filename=str(src_path))
    used_names = names_used_in_module(tree)

    # collect ImportFrom nodes with star
    star_nodes: List[ast.ImportFrom] = []
    for node in tree.body:
        if isinstance(node, ast.ImportFrom):
            # has star?
            if any(alias.name == "*" for alias in node.names):
                star_nodes.append(node)

    if not star_nodes:
        return text  # no changes

    lines = text.splitlines()
    # We'll replace lines by lineno; track replacements as {lineno: new_line}
    replacements: dict[int, str] = {}

    for node in star_nodes:
        target_file = resolve_import_target(src_path, node.level or 0, node.module)
        if target_file is None:
            # can't resolve -> leave as-is
            continue

        defs, explicit_all = top_level_defs_and_all(target_file)
        exported = explicit_all if explicit_all is not None else {n for n in defs if not n.startswith("_")}

        used_from_target = sorted(exported & used_names)
        if not used_from_target:
            # nothing recognized as used -> keep original (safer)
            continue

        # Build replacement line. Preserve indentation.
        indent = " " * (node.col_offset or 0)
        mod_repr = ("." * (node.level or 0)) + (node.module or "")
        replacements[node.lineno] = f"{indent}from {mod_repr} import {', '.join(used_from_target)}"

    if not replacements:
        return text

    new_lines: List[str] = []
    for i, line in enumerate(lines, start=1):
        new_lines.append(replacements.get(i, line))

    return "\n".join(new_lines)


# ---------- Directory walk ----------

def process_file(src_path: Path, dst_path: Path) -> None:
    text = read_text_safe(src_path)
    if text is None:
        # just copy if unreadable
        dst_path.parent.mkdir(parents=True, exist_ok=True)
        return
    try:
        new_text = expand_star_imports_in_text(text, src_path)
    except SyntaxError:
        new_text = text  # keep as-is on parse failure
    write_text(dst_path, new_text)


def main():
    ap = argparse.ArgumentParser(description="Replace `from ... import *` with explicit imports in a tree.")
    ap.add_argument("--input", required=True, help="Input directory to scan")
    ap.add_argument("--output", required=True, help="Output directory to write cleaned files")
    args = ap.parse_args()

    in_dir = Path(args.input).resolve()
    out_dir = Path(args.output).resolve()

    for root, _, files in os.walk(in_dir):
        root_path = Path(root)
        rel = root_path.relative_to(in_dir)
        for fname in files:
            if not fname.endswith(".py"):
                continue
            src_path = root_path / fname
            dst_path = out_dir / rel / fname
            process_file(src_path, dst_path)
            print(f"[ok] {src_path.relative_to(in_dir)} -> {dst_path.relative_to(out_dir)}")

if __name__ == "__main__":
    main()
