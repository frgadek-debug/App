"""Module boundaries from the project rules, checked on every test run.

- shared never imports modules or the app shell
- a module never imports the app shell
- a module imports another module only through its public package (`dzien.modules.x`),
  and only the dashboard (Daily Hub) composes other modules
"""

import ast
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src" / "dzien"
MODULES = SRC / "modules"
COMPOSERS = {"dashboard"}
MAX_LINES = 300


def _imports(path: Path) -> list[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    names: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module:
            names.append(node.module)
        elif isinstance(node, ast.Import):
            names.extend(alias.name for alias in node.names)
    return names


def _python_files(root: Path) -> list[Path]:
    return sorted(root.rglob("*.py"))


def test_shared_does_not_depend_on_features():
    for path in _python_files(SRC / "shared"):
        for name in _imports(path):
            assert not name.startswith(("dzien.modules", "dzien.app")), f"{path}: {name}"


def test_modules_respect_boundaries():
    for module_dir in sorted(
        p for p in MODULES.iterdir() if p.is_dir() and p.name != "__pycache__"
    ):
        own = f"dzien.modules.{module_dir.name}"
        for path in _python_files(module_dir):
            for name in _imports(path):
                assert not name.startswith("dzien.app"), f"{path}: {name}"
                if not name.startswith("dzien.modules.") or name.startswith(own):
                    continue
                parts = name.split(".")
                assert len(parts) == 3, f"{path} reaches into internals: {name}"
                assert module_dir.name in COMPOSERS, f"{path} imports another module: {name}"


def test_files_stay_small():
    for path in _python_files(SRC):
        lines = len(path.read_text(encoding="utf-8").splitlines())
        assert lines <= MAX_LINES, f"{path} has {lines} lines"
