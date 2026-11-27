"""pytest 共享夹具：仓根目录与 src 路径。"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import pytest  # noqa: E402


@pytest.fixture(scope="session")
def root() -> Path:
    return ROOT


@pytest.fixture(scope="session")
def guide_md(root: Path) -> str:
    return (root / "docs" / "wording-guide.md").read_text(encoding="utf-8")
