# Codex Project Playbook

面向中文用户的 Codex 项目开发实战手册。

这个仓库记录如何用 Codex 稳定推进真实本地项目：从开局说明目标和边界，到 Windows/Python 工程卫生、中文编码、Git 私有数据保护、长周期项目管理和最终收口。

## 适合谁

- 第一次用 Codex 做真实项目的中文用户。
- 使用 Windows、Python、Git、PowerShell 的本地开发者。
- 想让 Codex 长期参与项目，而不只是生成一次性代码的人。

## 不是什么

- 不是 OpenAI 或 Codex 官方文档的替代品。
- 不是模型评测、提示词玄学或 AI 新闻合集。
- 不是金融、交易、平台采集或账号操作建议。

## 推荐阅读顺序

1. [为什么需要这本手册](docs/00-introduction.md)
2. [新项目启动](docs/01-new-project-start.md)
3. [和 Codex 协作的语言范式](docs/02-collaboration-patterns.md)
4. [Windows + Python 工程卫生](docs/03-windows-python-hygiene.md)
5. [中文编码与 PowerShell](docs/04-encoding-and-chinese.md)
6. [Git、私有数据与 worktree](docs/05-git-and-private-data.md)
7. [长周期项目管理](docs/06-long-running-projects.md)
8. [项目收口](docs/07-project-closing.md)

## 可复制资产

- [新项目启动模板](templates/new-project-starter.md)
- [AGENTS 示例](templates/AGENTS.example.md)
- [Python 本地数据 .gitignore 示例](templates/gitignore-python-local-data.example)
- [Windows Python 测试卫生探针](templates/test_windows_python_hygiene.py)
- [pytest pyproject 示例](templates/pyproject-pytest.example.toml)

## 检查清单

- [项目启动检查清单](checklists/project-start-checklist.md)
- [隐私与安全检查清单](checklists/privacy-safety-checklist.md)
- [项目收口检查清单](checklists/project-closing-checklist.md)

## 维护原则

每条经验都应说明适用场景、推荐做法和边界。不要把偶然经验包装成绝对规则，也不要公开任何私有项目数据。

## 发布状态

本仓库已公开发布。示例规则应以当前工具链的真实验证结果为准；环境变化时优先更新探针、适用边界和回退条件，避免把一次性故障写成永久规则。
