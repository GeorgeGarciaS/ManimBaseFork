#!/usr/bin/env python3
"""
Autogenerate per-class files (with dependent functions & classes) from a source directory.

Rules:
- Only generate a file for classes that have a "## Preview" marker (in the class body or
  within a few lines directly above the class).
- Keep only imports containing 'manim_imports_ext'.
- Ignore class deps named 'InteractiveScene' and 'Scene'.
- Output order:
  1) Imports (allowed-list imports first, then filtered manim imports)
  2) Global variables (ALL_CAPS from sibling files' top blocks, if used)
  3) Dependent classes
  4) Dependent functions
  5) Main class (at the end)
- Output path: <OUT_DIR>/<SOURCE_FILE_STEM>/<MainClassName>/snippet.py
  e.g. out/arrow_to_qc/ArrowToQC/snippet.py
"""

import argparse
import ast
import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple, Optional

# --------------- Utilities ---------------
def read_text(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return p.read_text(encoding="utf-8", errors="ignore")

def get_source_segment(src: str, node: ast.AST) -> str:
    try:
        seg = ast.get_source_segment(src, node)
        if seg:
            return seg
    except Exception:
        pass
    if hasattr(node, "lineno") and hasattr(node, "end_lineno"):
        lines = src.splitlines()
        part = lines[node.lineno - 1 : node.end_lineno]
        return "\n".join(part)
    return ""

def unparse_import(node: ast.AST) -> Optional[str]:
    try:
        if hasattr(ast, "unparse"):
            return ast.unparse(node)
    except Exception:
        pass
    if isinstance(node, ast.Import):
        names = ", ".join([f"{a.name} as {a.asname}" if a.asname else a.name for a in node.names])
        return f"import {names}"
    if isinstance(node, ast.ImportFrom):
        module = node.module or ""
        names = ", ".join([f"{a.name} as {a.asname}" if a.asname else a.name for a in node.names])
        level = "." * (node.level or 0)
        return f"from {level}{module} import {names}"
    return None

# --------------- Structures ---------------
class ModuleIndex:
    def __init__(self, path: Path, src: str):
        self.path = path
        self.src = src
        self.imports: List[str] = []
        self.functions: Dict[str, ast.FunctionDef] = {}
        self.classes: Dict[str, ast.ClassDef] = {}

def is_py_file(p: Path) -> bool:
    return p.suffix == ".py" and p.is_file()

def should_skip_dir(dirname: str, exclude_list: Set[str]) -> bool:
    return dirname in exclude_list

# --------------- Collectors ---------------
class CallCollector(ast.NodeVisitor):
    def __init__(self):
        self.calls: Set[str] = set()
    def visit_Call(self, node: ast.Call):
        if isinstance(node.func, ast.Name):
            self.calls.add(node.func.id)
        self.generic_visit(node)

class NameCollector(ast.NodeVisitor):
    """Collect all simple Name identifiers used in a subtree."""
    def __init__(self):
        self.names: Set[str] = set()
    def visit_Name(self, node: ast.Name):
        self.names.add(node.id)
        self.generic_visit(node)

def collect_module_index(py_path: Path) -> Optional[ModuleIndex]:
    src = read_text(py_path)
    try:
        tree = ast.parse(src, filename=str(py_path))
    except SyntaxError:
        return None
    idx = ModuleIndex(py_path, src)
    for node in tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            line = unparse_import(node)
            if line:
                idx.imports.append(line)
        elif isinstance(node, ast.FunctionDef):
            idx.functions[node.name] = node
        elif isinstance(node, ast.ClassDef):
            idx.classes[node.name] = node
    return idx

def collect_calls_in_class(class_node: ast.ClassDef) -> Set[str]:
    c = CallCollector()
    for stmt in class_node.body:
        c.visit(stmt)
    return c.calls

def collect_calls_in_function(fn_node: ast.FunctionDef) -> Set[str]:
    c = CallCollector()
    c.visit(fn_node)
    return c.calls

def _collect_names_in_annotation(ann: ast.AST, out: Set[str]):
    for node in ast.walk(ann):
        if isinstance(node, ast.Name):
            out.add(node.id)

def collect_class_refs_in_class(class_node: ast.ClassDef) -> Set[str]:
    refs: Set[str] = set()
    for base in class_node.bases:
        if isinstance(base, ast.Name):
            refs.add(base.id)
    refs |= collect_calls_in_class(class_node)
    for stmt in class_node.body:
        if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef)):
            for arg in list(stmt.args.args) + list(stmt.args.kwonlyargs):
                if arg.annotation:
                    _collect_names_in_annotation(arg.annotation, refs)
            if stmt.returns:
                _collect_names_in_annotation(stmt.returns, refs)
        elif isinstance(stmt, ast.AnnAssign) and stmt.annotation:
            _collect_names_in_annotation(stmt.annotation, refs)
    return refs

# --------------- Dependency Resolution ---------------
IGNORED_CLASS_NAMES = {"InteractiveScene", "Scene"}

def build_index_by_dir(modules: List[ModuleIndex]):
    by_dir_fn: Dict[Path, Dict[str, Tuple[ModuleIndex, ast.FunctionDef]]] = {}
    by_dir_cls: Dict[Path, Dict[str, Tuple[ModuleIndex, ast.ClassDef]]] = {}
    for mi in modules:
        d = mi.path.parent
        by_dir_fn.setdefault(d, {})
        by_dir_cls.setdefault(d, {})
        for f, node in mi.functions.items():
            by_dir_fn[d].setdefault(f, (mi, node))
        for c, node in mi.classes.items():
            by_dir_cls[d].setdefault(c, (mi, node))
    return by_dir_fn, by_dir_cls

def resolve_class_deps(main_class: ast.ClassDef, mi: ModuleIndex, by_dir_cls: Dict[str, Tuple[ModuleIndex, ast.ClassDef]]):
    required = []
    seen = set()
    pending = [n for n in collect_class_refs_in_class(main_class)
               if n not in IGNORED_CLASS_NAMES and n != main_class.name]
    same_file = set(mi.classes.keys())

    while pending:
        name = pending.pop()
        if name in seen:
            continue
        target = None
        if name in same_file and name != main_class.name:
            target = (mi, mi.classes[name])
        elif name in by_dir_cls:
            target = by_dir_cls[name]
        if target:
            seen.add(name)
            required.append(target)
            for n in collect_class_refs_in_class(target[1]):
                if n not in seen and n not in IGNORED_CLASS_NAMES and n != main_class.name:
                    pending.append(n)
    required.sort(key=lambda t: (str(t[0].path), t[1].name))
    return required

def resolve_function_deps(classes: List[Tuple[ModuleIndex, ast.ClassDef]],
                          mi: ModuleIndex,
                          by_dir_fn: Dict[str, Tuple[ModuleIndex, ast.FunctionDef]]):
    required = []
    seen = set()
    pending = []
    for m, c in classes:
        pending.extend(list(collect_calls_in_class(c)))
    same_file = set(mi.functions.keys())

    def enqueue_from_fn(fn):
        for n in collect_calls_in_function(fn):
            if n not in seen:
                pending.append(n)

    while pending:
        name = pending.pop()
        if name in seen:
            continue
        target = None
        if name in same_file:
            target = (mi, mi.functions[name])
        elif name in by_dir_fn:
            target = by_dir_fn[name]
        if target:
            seen.add(name)
            required.append(target)
            enqueue_from_fn(target[1])
    required.sort(key=lambda t: (str(t[0].path), t[1].name))
    return required

# --------------- Preview detection ---------------
def class_has_preview(module_src: str, class_node: ast.ClassDef, context_lines_above: int = 6) -> bool:
    src_lines = module_src.splitlines()
    class_seg = get_source_segment(module_src, class_node) or ""
    if "## Preview" in class_seg:
        return True
    if hasattr(class_node, "lineno"):
        start = max(0, class_node.lineno - 1 - context_lines_above)
        end = class_node.lineno - 1
        header = "\n".join(src_lines[start:end])
        if "## Preview" in header:
            return True
    return False

# --------------- File Generation ---------------
DEFAULT_TEMPLATE = """# Auto-generated file for {{CLASS_NAME}} from {{MODULE_PATH}}
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

{{IMPORTS}}
{{GLOBALS}}

# ---- Dependent classes ----
{{CLASSES}}

# ---- Dependent functions ----
{{FUNCTIONS}}

# ---- Class ----
{{CLASS_CODE}}
"""

def render_template(template: str, ctx: Dict[str, str]) -> str:
    for k, v in ctx.items():
        template = template.replace(f"{{{{{k}}}}}", v)
    return template

def unique_preserve_order(items: List[str]):
    seen, out = set(), []
    for i in items:
        if i not in seen and i.strip():
            seen.add(i)
            out.append(i)
    return out

def filter_imports(imports: List[str]) -> List[str]:
    return [imp for imp in imports if "manim_imports_ext" in imp]

def make_output_path(out_dir: Path, module_rel: Path, class_name: str) -> Path:
    """
    Output path:
      <out_dir>/<module_rel.stem>/<class_name>/snippet.py
    Example:
      out/arrow_to_qc/ArrowToQC/snippet.py
    """
    # Light sanitization in case class name has odd characters
    safe_class = re.sub(r'[\\/]+', '_', class_name).strip()
    subdir = out_dir / module_rel.stem / safe_class
    subdir.mkdir(parents=True, exist_ok=True)
    return subdir / "snippet.py"

# ---- Allowed import copy configuration ----
# Format: (exact_import_line_in_source, exposed_name_used_in_code)
ALLOWED_IMPORT_COPY: List[Tuple[str, str]] = [
    ("import pandas as pd", "pd"),
    ("import gzip", "gzip"),
    ("from matplotlib import colormaps", "colormaps"),
]

def collect_used_names_from_src(src: str) -> Set[str]:
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return set()
    nc = NameCollector()
    nc.visit(tree)
    return nc.names

def compute_allowed_imports_to_copy(main_file_imports: List[str], combined_snippet_src: str) -> List[str]:
    """
    Insert an allowed import only if:
      1) The main source file had the exact same import line, and
      2) The exposed name is actually used in the snippet.
    """
    used_names = collect_used_names_from_src(combined_snippet_src)
    out: List[str] = []
    for import_line, exposed_name in ALLOWED_IMPORT_COPY:
        if exposed_name in used_names and any(import_line == imp.strip() for imp in main_file_imports):
            out.append(import_line)
    return out

# ---- Globals discovery (ALL_CAPS at very top of sibling files) ----
def _is_all_caps_name(n: str) -> bool:
    return bool(re.fullmatch(r"[A-Z][A-Z0-9_]*", n))

def _top_of_file_globals(src: str) -> List[Tuple[str, str]]:
    """
    Return a list of (NAME, SOURCE_LINE) for ALL_CAPS assignments found in the
    *leading top-of-file block*, i.e., before the first non-(Import/ImportFrom/Assign/AnnAssign) stmt.
    - Supports Assign and AnnAssign with Name targets only.
    - Stops scanning once we hit a def/class/other statements.
    """
    out: List[Tuple[str, str]] = []
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return out

    for node in tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom, ast.Assign, ast.AnnAssign)):
            # still in the top block
            if isinstance(node, (ast.Assign, ast.AnnAssign)):
                targets = []
                if isinstance(node, ast.Assign):
                    for t in node.targets:
                        if isinstance(t, ast.Name):
                            targets.append(t.id)
                else:  # AnnAssign
                    if isinstance(node.target, ast.Name):
                        targets.append(node.target.id)
                for name in targets:
                    if _is_all_caps_name(name):
                        line = get_source_segment(src, node).rstrip()
                        out.append((name, line))
        else:
            # first non-top-block node => stop
            break
    return out

def collect_dir_top_globals(modules_in_dir: List[ModuleIndex]) -> List[Tuple[str, str]]:
    """
    From every module in the directory, gather top-of-file ALL_CAPS constants.
    """
    globals_pairs: List[Tuple[str, str]] = []
    for mi in modules_in_dir:
        globals_pairs.extend(_top_of_file_globals(mi.src))
    # Dedup by NAME (keep first occurrence to preserve original order across files)
    seen: Set[str] = set()
    deduped: List[Tuple[str, str]] = []
    for name, line in globals_pairs:
        if name not in seen:
            seen.add(name)
            deduped.append((name, line))
    return deduped

def filter_globals_used(globals_pairs: List[Tuple[str, str]], combined_snippet_src: str) -> List[str]:
    """
    Keep only globals that are actually referenced in the final snippet.
    """
    used = collect_used_names_from_src(combined_snippet_src)
    lines: List[str] = []
    for name, line in globals_pairs:
        if name in used:
            lines.append(line)
    return lines

# --------------- Main ---------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--template", default=None)
    ap.add_argument("--exclude", default="_build,venv,.venv,__pycache__")
    args = ap.parse_args()

    in_dir = Path(args.input).resolve()
    out_dir = Path(args.output).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    exclude = {x.strip() for x in args.exclude.split(",") if x.strip()}
    if str(out_dir).startswith(str(in_dir)):
        exclude.add(out_dir.name)

    tpl = read_text(Path(args.template)) if args.template else DEFAULT_TEMPLATE

    py_files = []
    for root, dirs, files in os.walk(in_dir):
        dirs[:] = [d for d in dirs if not should_skip_dir(d, exclude)]
        for f in files:
            p = Path(root) / f
            if is_py_file(p):
                py_files.append(p)

    modules = [mi for p in py_files if (mi := collect_module_index(p))]
    by_dir_fn, by_dir_cls = build_index_by_dir(modules)

    # Group modules by directory for quick global collection
    modules_by_dir: Dict[Path, List[ModuleIndex]] = {}
    for mi in modules:
        modules_by_dir.setdefault(mi.path.parent, []).append(mi)

    for mi in modules:
        fn_idx = by_dir_fn[mi.path.parent]
        cls_idx = by_dir_cls[mi.path.parent]
        rel_module = mi.path.relative_to(in_dir)

        # Collect once per dir: the top-of-file ALL_CAPS globals that may be needed
        dir_top_globals = collect_dir_top_globals(modules_by_dir[mi.path.parent])

        for cname, cnode in mi.classes.items():
            if not class_has_preview(mi.src, cnode):
                continue

            class_deps = resolve_class_deps(cnode, mi, cls_idx)
            all_classes = [(mi, cnode)] + class_deps
            fn_deps = resolve_function_deps(all_classes, mi, fn_idx)

            # Gather imports from all contributing modules (still filtered to manim_imports_ext)
            all_imports = (
                mi.imports +
                [imp for m, _ in class_deps for imp in m.imports if m is not mi] +
                [imp for m, _ in fn_deps for imp in m.imports if m is not mi]
            )
            filtered_manim_imports = unique_preserve_order(filter_imports(all_imports))

            # Build code blocks
            class_blocks = [get_source_segment(m.src, n).rstrip() for m, n in class_deps]
            fn_blocks = [get_source_segment(m.src, n).rstrip() for m, n in fn_deps]
            class_src = get_source_segment(mi.src, cnode).strip()

            # Combined snippet source for usage analysis (classes + fns + main class)
            combined_snippet_src = "\n\n".join([*class_blocks, *fn_blocks, class_src])

            # Allowed imports (check usage AND presence in the main file)
            allowed_imports = compute_allowed_imports_to_copy(mi.imports, combined_snippet_src)

            # Final import block: allowed imports first (at top), then filtered manim imports
            import_block = "\n".join(unique_preserve_order(allowed_imports + filtered_manim_imports))

            # Globals: keep only those referenced by the snippet
            globals_lines = filter_globals_used(dir_top_globals, combined_snippet_src)
            globals_block = ""
            if globals_lines:
                globals_block = "# ---- Global variables ----\n" + "\n".join(globals_lines).strip() + "\n"

            ctx = {
                "CLASS_NAME": cname,
                "MODULE_PATH": str(rel_module),
                "IMPORTS": import_block,
                "GLOBALS": globals_block,
                "CLASSES": "\n\n".join(class_blocks).strip(),
                "FUNCTIONS": "\n\n".join(fn_blocks).strip(),
                "CLASS_CODE": class_src,
            }
            rendered = render_template(tpl, ctx)

            out_path = make_output_path(out_dir, rel_module, cname)
            out_path.write_text(rendered, encoding="utf-8")
            print(f"[ok] Wrote: {out_path}")

if __name__ == "__main__":
    sys.exit(main())
