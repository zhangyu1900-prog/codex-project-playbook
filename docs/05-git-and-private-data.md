# Git、私有数据与 worktree

Git 不跟踪 ignored 文件，但 ignored 文件仍然真实占用磁盘。项目收口或删除 worktree 前，必须检查私有数据是否还在里面。

## 默认不要提交

- Cookie、登录态、浏览器 profile。
- 数据库、原始归档、下载图片。
- 私有报告、密钥、个人研究数据。
- 大型缓存和临时文件。

## 推荐检查命令

```powershell
git ls-files data reports
git status --ignored
```

`git ls-files data reports` 应该没有输出。只要有输出，就说明私有数据目录中有文件被 Git 跟踪，需要先处理。

## 删除 worktree 前

先检查这些目录：

```text
data/
reports/
browser-profile/
playwright/.auth/
storage_state*.json
```

确认数据已经迁移或不再需要后，再删除 worktree。

