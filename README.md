# openclaw-docs

Claude Code skill，用于搜索和获取 [openclaw](https://docs.openclaw.ai) 官网文档内容。

## 安装

将本仓库克隆到 Claude Code skills 目录：

```bash
git clone <repo> ~/.claude/skills/openclaw-docs
```

## 使用

在 Claude Code 中直接提问关于 openclaw 的问题，skill 会自动搜索文档并回答。

也可以手动调用脚本：

```bash
# 搜索关键词
python scripts/openclaw_docs.py search "soul" [--lang en]

# 获取完整页面内容
python scripts/openclaw_docs.py get "concepts/soul"
```

## 原理

1. 通过 mintlify 搜索 API 检索相关页面
2. 使用 [Jina Reader](https://jina.ai/reader/) 获取页面 markdown 内容
3. 基于文档内容回答问题

## 依赖

Python 3，仅使用标准库，无需额外安装。
