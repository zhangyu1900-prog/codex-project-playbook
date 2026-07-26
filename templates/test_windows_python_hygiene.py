from __future__ import annotations

import sqlite3
from pathlib import Path


def test_native_tmp_path_supports_chinese_roundtrip(tmp_path: Path) -> None:
    target = tmp_path / "中文目录" / "记录.md"
    target.parent.mkdir()
    target.write_text("中文输出：编码探针", encoding="utf-8")
    assert target.read_text(encoding="utf-8") == "中文输出：编码探针"


def test_sqlite_default_journal_roundtrip(tmp_path: Path) -> None:
    database = tmp_path / "测试.sqlite3"

    with sqlite3.connect(database) as connection:
        connection.execute("create table sample (value text not null)")
        connection.execute("insert into sample values (?)", ("中文记录",))
        connection.commit()
        row = connection.execute("select value from sample").fetchone()

    assert row == ("中文记录",)
