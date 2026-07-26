# Windows + Python 工程卫生

Windows 上的 Python 测试问题应当先探测、后降级。不要因为项目使用 pytest、SQLite 或 Codex，就默认接管临时目录或修改数据库行为。

## 先记录真实环境

开始修改前，至少确认：

```powershell
python -c "import locale,sys,tempfile; print(sys.executable); print(sys.version); print('venv=', sys.prefix != sys.base_prefix); print('utf8_mode=', sys.flags.utf8_mode); print('stdout=', sys.stdout.encoding); print('fs=', sys.getfilesystemencoding()); print('preferred=', locale.getpreferredencoding(False)); print('temp=', tempfile.gettempdir())"
python -m pytest --version
```

同时检查项目声明的 Python 版本、虚拟环境、依赖约束、pytest 配置、`.gitignore` 和正式验收命令。日常解释器通过一组测试，不等于项目声明的全部 Python 版本都通过。

如果任务只是只读审查，只检查配置、ACL、依赖元数据和已有测试产物；不要运行会创建文件的探针或测试。

## Python 版本策略

- 每条仍受支持的 Python 分支及时升级到最新维护版本。
- 应用项目同时测试声明的最低版本和当前稳定版本；开发机升级不等于必须立刻提高 `requires-python`。
- 下一版 Python 的 beta/RC 可作为提前发现兼容问题的非阻塞测试，不应直接取代稳定生产环境。
- 提高最低版本前，确认依赖包、部署环境和正式验收基线已经迁移。
- 做兼容性结论前，把活动解释器和直接依赖版本与 lock、constraints 或验收清单逐项比较。

## pytest 临时目录

默认使用 pytest 原生 `tmp_path` 和 `tmp_path_factory`。原生实现已经处理每个测试的唯一目录、并发运行和历史保留；不要仅因运行在 Windows 上就在 `conftest.py` 中重写这两个 fixture。

推荐限制保留范围：

```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
tmp_path_retention_policy = "failed"
tmp_path_retention_count = "2"
```

先用一个包含中文路径的最小测试确认真实行为，模板见 [test_windows_python_hygiene.py](../templates/test_windows_python_hygiene.py)。

直接编写独立探针时，应使用本次运行唯一的可丢弃目录，并保证异常时也能清理；不要复用用户数据目录。

只有系统临时目录确实出现 `PermissionError` 或 ACL 问题时，才使用项目内、已忽略的临时根目录。优先通过单次命令设置 `PYTEST_DEBUG_TEMPROOT`，或给 `--basetemp` 传入本次运行独占的目录，继续保留 pytest 原生 fixture。

`--basetemp` 会在运行前清空目标目录，不能指向用户数据，也不应让并行的独立 pytest 进程共享一个固定目标。

## pytest cache

`.pytest_cache` 与 `tmp_path` 是两套机制。通常只需把 `.pytest_cache/` 加入 `.gitignore`；禁用 `cacheprovider` 会同时失去 `--lf` 等功能，只有项目明确不需要这些功能时才使用：

```toml
addopts = "-p no:cacheprovider"
```

## SQLite

先在测试目标目录完成普通文件读写和最小 SQLite 事务。默认 journal 正常时，不要为了“Windows 兼容”主动改成其他模式。

遇到 `sqlite3.OperationalError: disk I/O error` 时：

1. 记录数据库路径、所在磁盘和默认 journal。
2. 确认所有连接都能正常关闭。
3. 按需比较 `delete`、`truncate` 和 `wal`。
4. 只有可重复的文件系统或运行器问题存在时，才在测试范围内使用 `truncate`。

需要模拟生产行为的测试必须保留生产 journal 语义。不要默认使用 `journal_mode=off`。

## 验证与清理

迁移临时目录策略后：

```powershell
python -m pytest -q
git status --short
```

执行完整测试或验收脚本前，先检查它是否会联网、发布、更新受版本控制的证据或生成正式报告；超出当前授权时应改用隔离克隆或明确的临时输出目录。

再检查项目内是否继续产生无界临时目录。清理旧缓存前应确认测试通过、没有 pytest 进程占用、目标是被忽略的项目缓存目录，并核对解析后的绝对路径。测试生成的嵌套 Git 仓库可能含只读 object 文件，只能在已经验证的缓存根目录内解除其只读属性。

## 官方参考

- [pytest 临时目录与保留策略](https://docs.pytest.org/en/stable/how-to/tmp_path.html)
- [pytest 配置参考](https://docs.pytest.org/en/stable/reference/reference.html)
