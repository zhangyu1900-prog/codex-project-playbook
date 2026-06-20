# Windows + Python 工程卫生

Windows 本地环境中，pytest 临时目录、SQLite journal、缓存路径经常成为隐性问题。建议新项目从第一天就固定策略。

## pytest 临时目录

不要只依赖系统临时目录、`TEMP`、`TMP` 或 pytest `--basetemp`。推荐在项目内使用：

```text
data/cache/pytest-tmp/
```

并在 `tests/conftest.py` 中固定 `tmp_path` 和 `tmp_path_factory`。模板见 [pytest-conftest-windows.py](../templates/pytest-conftest-windows.py)。

## pytest cache

如果项目不需要 pytest cache，建议在 `pyproject.toml` 中加入：

```toml
[tool.pytest.ini_options]
addopts = "-p no:cacheprovider"
```

## SQLite

测试数据库写入项目内临时目录，真实数据库写入 `data/db/`。如果 Windows 环境出现 SQLite `disk I/O error`，优先调查 journal 模式，常见可用策略是：

```python
with sqlite3.connect(database_path) as conn:
    conn.execute("pragma journal_mode=truncate")
```

不要默认使用 `journal_mode=off`，除非明确接受耐久性下降。

## 验证命令

```powershell
python -m pytest
git status --short
```

