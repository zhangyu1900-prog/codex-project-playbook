# 中文编码与 PowerShell

中文项目在 Windows 上常见的问题是：文件本身是 UTF-8，但 PowerShell、Excel、控制台显示或管道写入使用了不同编码，最后中文变成乱码或问号。

## 推荐编码

- Markdown：UTF-8。
- JSON：UTF-8。
- HTML：UTF-8。
- 普通文本：UTF-8。
- 给 Excel 打开的 CSV：UTF-8 with BOM，也就是 Python 的 `utf-8-sig`。

## Python 写法

```python
path.write_text(content, encoding="utf-8")
content = path.read_text(encoding="utf-8")

with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
```

## PowerShell 风险

避免用裸重定向或未指定编码的管道写中文正式文档：

```powershell
"中文内容" > file.md
some-command | Set-Content file.md
```

推荐显式编码：

```powershell
Set-Content -Path .\file.md -Value $content -Encoding UTF8
Out-File -FilePath .\file.md -Encoding UTF8
```

`chcp 65001` 主要影响控制台显示，不等于所有文件写入都安全。

## 中文 roundtrip 测试

```python
def test_chinese_text_roundtrip(tmp_path):
    text = "计划 复盘 方向 品种 中文不应变成问号"
    path = tmp_path / "note.md"
    path.write_text(text, encoding="utf-8")
    assert path.read_text(encoding="utf-8") == text
    assert "?" not in path.read_text(encoding="utf-8")
```

