# Examined

Examined 是一套个人决策 Skill。它帮你分开证据、推断、个人取舍与 AI 建议，并留下可以回溯的判断：**我当时怎么看，什么改变了我，后来发生了什么？**

## 五分钟试用

在能读取本地文件的 AI 助手中打开这个仓库，给它这段指令：

> 读 SKILL.md。只使用 examples/demo-me 里的虚构记录，不读其他个人目录、不连接 Drive、不写文件。从总览开始：原先的判断是什么，什么改变了它？哪个取舍没有变？复盘结果能证明什么，又不能证明什么？

[打开虚构演示](examples/demo-me/README.md)。它不要求真实账户、云连接或用户个人数据。

## 开始自己的记录

1. 在 Skill 仓库之外建立个人记录目录。可以从 [模板](templates/) 开始，或在 Python 3.10+ 环境安装 `PyYAML` 后运行 `python scripts/new_me.py ../examined-me`。生成器拒绝覆盖非空目录，也不会创建或上传远端仓库。
2. 在对话中明确提供个人记录目录；本地脚本也支持 `EXAMINED_ME`。实际可读取什么由宿主权限决定。首次没有记录时，AI 只能给通用分析，不会推定你采纳了借用原则。
3. 对重要讨论，确认草稿后才保存。随后用 `python scripts/check_me.py ../examined-me` 验证结构和关联。该检查不判断事实真假或生成内容质量。

## 三个存储边界

| 存储 | 用途 |
|---|---|
| 本公开仓库 | Skill、模板、校验器、完全虚构的示例 |
| 个人记录目录 | 自己的原则、摘要、洞见、决定与复盘；可只在本地，需同步时单独管理权限 |
| 私有 Google Drive | 原始报告、账单、导出和契约约定的记录；日志只留最少必要的事实和出处 |

只授权处理当前问题所需的信息。别把真实案例改名换数字后用作公开示例；也别在 Issue、PR、测试、截图、提交信息或发布附件里放真实个人数据。

## 检查与发布

```sh
python -m pip install PyYAML openpyxl pytest
python -m pytest -q
python scripts/check_skill.py
python scripts/check_me.py examples/demo-me
python scripts/privacy_scan.py --current-tree
python scripts/privacy_scan.py --git-history
```

在实际待发布的检出中运行检查；隐私扫描只是一道筛查，还要人工检查提交元数据和二进制附件。[首版说明与发布门槛](docs/release-v0.1.0.md)。

## 来源与许可声明

资产模块部分材料改自 [Personal Finance OS](https://github.com/GL-Wallace/personal-finance-os)，保留其 [MIT 版权及许可声明](licenses/personal-finance-os.txt)。该声明适用于来自该项目的材料。
