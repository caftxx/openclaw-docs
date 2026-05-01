---
name: openclaw-docs
description: 搜索和获取 openclaw 官网文档内容。当用户询问 openclaw 的功能、概念、API 用法等问题时激活。
user-invocable: true
---

# openclaw-docs

搜索 openclaw 官网文档、获取文档页面内容。

## 脚本位置

`scripts/openclaw_docs.py`（相对于本 skill 文件所在目录）。

执行时使用完整路径：`<此 SKILL.md 所在目录>/scripts/openclaw_docs.py`

## 功能一：搜索关键词

```
python <skill_dir>/scripts/openclaw_docs.py search "<关键词>" [--lang en]
```

- 默认语言 `en`，可选 `zh` 等
- 输出：JSON 对象，`results` 数组，每项包含：
  - `page`：页面路径，如 `concepts/soul`
  - `header`：匹配标题片段
  - `content`：匹配内容片段
  - `score`：相关度分数

## 功能二：获取文档内容

```
python <skill_dir>/scripts/openclaw_docs.py get "<page>"
```

- `<page>` 来自搜索结果的 `page` 字段，如 `concepts/soul`
- 输出：markdown 格式的完整页面内容

## 典型使用流程

1. 先搜索关键词，获取相关页面列表
2. 取最相关结果的 `page` 字段
3. 调用 get 获取该页面完整内容
4. 基于文档内容回答用户问题
