# 中文编码与 PowerShell

中文项目的编码问题至少包含三个边界：仓库文件、PowerShell 自身、PowerShell 启动的原生进程。`chcp 65001` 只能解决其中一部分。

## 仓库文件

- Markdown、JSON、HTML 和普通文本：UTF-8。
- 给 Excel 直接打开的 CSV：按消费端需要使用 UTF-8 with BOM，即 Python 的 `utf-8-sig`。
- Python 文件读写始终显式指定编码。

```python
path.write_text(content, encoding="utf-8")
content = path.read_text(encoding="utf-8")

with csv_path.open("w", encoding="utf-8-sig", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
```

## 分别检查 PowerShell 和 Python

```powershell
Write-Output "中文输出：编码探针"

[pscustomobject]@{
    CodePage = (& "$env:SystemRoot\System32\chcp.com")
    ConsoleInput = [Console]::InputEncoding.WebName
    ConsoleOutput = [Console]::OutputEncoding.WebName
    PowerShellOutput = $OutputEncoding.WebName
}

python -c "import locale,sys; print('中文输出：编码探针'); print('utf8_mode=', sys.flags.utf8_mode); print('stdout=', sys.stdout.encoding); print('preferred=', locale.getpreferredencoding(False))"
```

PowerShell 中文正常而 Python 中文乱码，通常说明子进程 stdout/stderr 连接到管道后仍使用 Windows 系统区域编码。`$OutputEncoding` 主要影响 PowerShell 向外部程序发送内容，不能代替 Python 自身的标准流配置。

## Codex 专用配置

如果只希望 Codex PowerShell 会话统一使用 UTF-8，可在当前用户的 PowerShell profile 中限定：

```powershell
if ($env:CODEX_THREAD_ID -or $env:CODEX_SHELL) {
    $codexUtf8 = [System.Text.UTF8Encoding]::new($false)

    & "$env:SystemRoot\System32\chcp.com" 65001 > $null
    [Console]::InputEncoding = $codexUtf8
    [Console]::OutputEncoding = $codexUtf8
    $global:OutputEncoding = $codexUtf8
    $env:PYTHONUTF8 = "1"
}
```

重新启动 Codex 任务后验证；当前命令需要临时覆盖时可使用：

```powershell
python -X utf8 -m pytest -q
```

不要未经确认修改普通 PowerShell 会话、系统区域设置或机器级环境变量。专门验证 Windows 本地代码页行为的测试也不应强制启用 UTF-8 模式。

## 中文 roundtrip 测试

```python
def test_chinese_text_roundtrip(tmp_path):
    text = "计划 复盘 方向 品种 中文不应变成问号"
    path = tmp_path / "中文记录.md"
    path.write_text(text, encoding="utf-8")
    assert path.read_text(encoding="utf-8") == text
```

## 官方参考

- [Python 命令行与 `PYTHONUTF8`](https://docs.python.org/3/using/cmdline.html)
- [Python Windows 标准流编码](https://docs.python.org/3/library/sys.html)
- [PowerShell 字符编码](https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_character_encoding)

