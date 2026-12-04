---
title: "{{domain_title}}领域入口"
domains: ["{{domain_id}}"]
---

# {{domain_title}}领域入口

新建领域时，把本目录复制到 Skill 的 `domains/{{domain_id}}/`，并在私有仓库的 `manifest.yaml` 中登记同一个领域 id。

## 路由

（什么样的问题进入本领域，分别读取哪些文件。）

## 加载规则

通用的分诊档位以 Skill 的分诊规则为准。本节只写本领域在各档位下额外加载的内容：

| 档位 | 加载内容 |
|---|---|
| 简答 | 本领域摘要 |
| 标准 | 加上本领域原则和记录 |
| 完整 | 加上相关的历史日志；需要核对时读原件 |

## 操作规则

1. （本领域特有的操作规则。）

## 必备部分

- 本文件：领域入口。
- `contract.md`：数据契约，文件头带 `version`。
- 私有仓库 `manifest.yaml` 中的清单条目。
- 私有仓库中的原则文件 `principles/domains/{{domain_id}}.md` 与摘要文件 `summaries/{{domain_id}}.md`。
