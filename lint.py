#!/usr/bin/env python3
"""
lint.py - Enforces layer architecture for src/ directory.

Rules:
1. Every file under src/ belongs in exactly one layer directory.
2. Imports may only target layers in the file's "may import from" set.
3. No file exceeds 300 lines.

Layer dependency chain: types -> config -> repo -> service -> runtime -> ui
Cross-cutting: providers (may import types, config, utils, providers)
Leaf: utils (no internal imports allowed)
"""

import ast
import sys
from pathlib import Path
from typing import Set, Tuple, List, Optional

# Layer definitions with allowed imports
LAYER_DEFS = {
    "types": {"types"},
    "config": {"types", "config"},
    "utils": {"utils"},
    "providers": {"types", "config", "utils", "providers"},
    "repo": {"types", "config", "repo"},
    "service": {"types", "config", "repo", "providers", "service"},
    "runtime": {"types", "config", "repo", "service", "providers", "runtime"},
    "ui": {"types", "config", "service", "runtime", "providers", "ui"},
}

ALL_LAYERS = set(LAYER_DEFS.keys())
MAX_LINES = 300

# Files to skip (e.g., __init__.py that may have special handling)
SKIP_FILES = {"__pycache__", ".pyc"}


def get_layer_from_path(filepath: Path) -> Optional[str]:
    """Determine which layer a file belongs to."""
    rel_path = filepath.relative_to(Path("/workspace/tower-rogue-1710"))
    parts = rel_path.parts
    if len(parts) >= 2 and parts[0] == "src":
        layer = parts[1]
        if layer in ALL_LAYERS:
            return layer
    return None


def get_imports(filepath: Path) -> Set[str]:
    """Extract all import statements from a Python file."""
    imports = set()
    try:
        content = filepath.read_text()
        tree = ast.parse(content, filename=str(filepath))
        
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.add(alias.name.split(".")[0])
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports.add(node.module.split(".")[0])
    except SyntaxError:
        pass
    return imports


def is_internal_import(module_name: str) -> bool:
    """Check if an import is internal (starts with 'src.')."""
    return module_name.startswith("src.") or module_name in ALL_LAYERS


def check_file(filepath: Path) -> List[str]:
    """Check a single file for violations. Returns list of error messages."""
    errors = []
    
    # Skip non-Python files and special directories
    if not filepath.suffix == ".py":
        return errors
    if any(part in SKIP_FILES for part in filepath.parts):
        return errors
    
    # Check line count
    try:
        lines = filepath.read_text().splitlines()
        if len(lines) > MAX_LINES:
            errors.append(f"{filepath}: exceeds {MAX_LINES} lines ({len(lines)} lines)")
    except Exception:
        pass
    
    # Determine layer and check imports
    layer = get_layer_from_path(filepath)
    if layer is None:
        # File is under src/ but not in a recognized layer
        if str(filepath).startswith("src/"):
            errors.append(f"{filepath}: not in a valid layer directory")
        return errors
    
    allowed = LAYER_DEFS[layer]
    imports = get_imports(filepath)
    
    for imp in imports:
        if is_internal_import(imp):
            # Resolve the import to a layer
            if imp == "src":
                errors.append(f"{filepath}: imports src without specifying layer")
                continue
            
            # Try to find which layer this import refers to
            # e.g., src.types, src.config, etc.
            imp_layer = imp.replace("src.", "")
            if imp_layer in ALL_LAYERS:
                if imp_layer not in allowed:
                    errors.append(
                        f"{filepath}: imports {imp_layer} which is not in allowed layers {allowed}"
                    )
            elif imp_layer != "src":
                # Check if it's a submodule within a layer
                # For simplicity, we treat any src.* import not in allowed as violation
                errors.append(
                    f"{filepath}: imports {imp} which may not be from a layer outside {allowed}"
                )
    
    return errors


def run_lint() -> int:
    """Run all checks. Returns 0 on success, 1 on failure."""
    src_dir = Path("/workspace/tower-rogue-1710/src")
    all_errors: List[str] = []
    
    if not src_dir.exists():
        print("Error: src/ directory not found")
        return 1
    
    # Find all Python files
    for filepath in src_dir.rglob("*.py"):
        errors = check_file(filepath)
        all_errors.extend(errors)
    
    if all_errors:
        print("Lint failed with the following violations:\n")
        for error in all_errors:
            print(f"  {error}")
        print(f"\n{len(all_errors)} error(s) found")
        return 1
    
    print("Lint passed: all files comply with layer architecture")
    return 0


if __name__ == "__main__":
    sys.exit(run_lint())
