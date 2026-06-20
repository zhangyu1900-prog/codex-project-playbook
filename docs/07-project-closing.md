# 项目收口

项目快完成时，重点从“继续做功能”转为“验证、合并、清理和沉淀”。

## 收口检查命令

```powershell
python -m pytest
git diff --check
git ls-files data reports
git status --short
git status --ignored
```

## 人工确认

- 是否有未提交代码。
- 是否误提交私有数据。
- 是否还有 ignored 大文件。
- 是否还有临时 worktree。
- 是否已经合并到主分支。
- 是否更新 README、进度文档或交接文档。

## 推荐提示词

```text
请判断项目是否可以收尾。
按顺序检查：测试、格式、Git 状态、私有数据是否误提交、ignored 大文件、worktree、阶段文档。
不要删除任何 ignored 私有数据，除非先确认它已经迁移或不再需要。
```

