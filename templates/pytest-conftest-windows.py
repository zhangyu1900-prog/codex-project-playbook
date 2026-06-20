from __future__ import annotations

import re
from pathlib import Path
from uuid import uuid4

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
TEST_TMP_ROOT = PROJECT_ROOT / "data" / "cache" / "pytest-tmp"


def _safe_name(value: str) -> str:
    name = re.sub(r"[^A-Za-z0-9_.-]+", "-", value).strip("-")
    return name or "tmp"


class ProjectTmpPathFactory:
    def __init__(self, root: Path):
        self.root = root

    def getbasetemp(self) -> Path:
        self.root.mkdir(parents=True, exist_ok=True)
        return self.root

    def mktemp(self, basename: str, numbered: bool = True) -> Path:
        self.root.mkdir(parents=True, exist_ok=True)
        safe_basename = _safe_name(basename)
        suffix = f"-{uuid4().hex}" if numbered else ""
        path = self.root / f"{safe_basename}{suffix}"
        path.mkdir()
        return path


@pytest.fixture(scope="session")
def tmp_path_factory() -> ProjectTmpPathFactory:
    return ProjectTmpPathFactory(TEST_TMP_ROOT)


@pytest.fixture
def tmp_path(request: pytest.FixtureRequest, tmp_path_factory: ProjectTmpPathFactory) -> Path:
    return tmp_path_factory.mktemp(request.node.name)

