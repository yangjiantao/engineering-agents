# engineering-agents

6 个角色、26 项共享技能。选择角色描述目标，角色按需读技能并交付结果；当前候选版本 0.5.0。

| 入口 | 负责 |
| --- | --- |
| [se-product-owner](roles/product-owner/SKILL.md) | 目标、规则、范围、玩法与验收 |
| [se-technical-lead](roles/technical-lead/SKILL.md) | 方案、编码、修复、重构及自测 |
| [se-quality-engineer](roles/quality-engineer/SKILL.md) | 风险、验证、探索及质量证据 |
| [se-delivery-engineer](roles/delivery-engineer/SKILL.md) | 构建、发布、迁移、恢复与可靠性 |
| [内容运营负责人（se-content-operations-lead）](roles/content-operations-lead/SKILL.md) | 产品推广、图文、短视频、渠道适配与反馈复盘 |
| [se-visual-designer](roles/visual-designer/SKILL.md) | 交互、视觉、资产与体验 |

## 在业务项目使用

- 首次接入 → `请使用 $se-technical-lead 初始化当前项目的工程协作配置，保留已有约定。`
- 日常交付 → `请使用 $se-technical-lead 实现订单日期筛选。按支付日期，含首尾两天，清空后恢复全部订单。交付到可提测，不发布。`
- 按需复盘 → `请使用 $se-product-owner 复盘本周工程协作，找出重复干预及下一次如何验证改进。`

项目接入按[最小清单](docs/project-context.example.md)核实事实。已有配置的项目可直接下发任务。软件变更按[交付流程](references/workflow.md)推进，按[完成标准](references/definition-of-done.md)报告结果。复盘使用可访问的历史和任务记录，不默认开启后台采集。

内容任务可使用 `$se-content-operations-lead`，由角色选择策划、图文及短视频技能。账号风格和成品由指定内容库维护，产品项目提供真实玩法、版本与采集工具；参见[内容上下文](references/content-context.md)。

## 安装与更新

Codex 适配支持 Python 3.10+、Linux/macOS 或 WSL；[宿主](https://learn.chatgpt.com/docs/build-skills)需能发现技能目录链接。

```sh
git clone https://github.com/yangjiantao/engineering-agents.git
cd engineering-agents
python3 adapters/codex/install.py check
python3 adapters/codex/install.py install
python3 adapters/codex/install.py status
```

默认在 `~/.agents/skills` 建立 32 个链接。同名其他内容会阻止安装；以 `--target-dir /absolute/path/to/skills` 适配实际发现目录。仓库须保留原位置，业务项目和用户配置不会被自动改写。

工作区干净时更新：`git pull --ff-only`，再执行 `check`、`install`，新开会话。每台机器须各自同步，没有后台更新。

用 `uninstall` 移除本仓库拥有的链接。移动仓库或回退到条目更少的版本前先在原位置卸载，再切版本重装；已发布标签可选 `v0.2.0`，不要假定候选标签存在。涉及旧入口时先读[迁移与回退](docs/local-migration.md)。

## 维护入口

- [runtime.md](references/runtime.md)：角色及独立技能均显式读取的执行约定。
- [catalog.json](catalog.json)：入口路径、技能依赖、主责与来源标识。
- [library.json](references/library.json)：按标识核查来源与实际阅读范围，任务执行不全量加载。
- [评估执行](evals/scenarios.md)：场景与证据，历史状态不证明当前版本已复评。

检查：`python3 adapters/codex/install.py check`；`python3 -m unittest discover -s tests -v`。仓库修改通过分支与 PR；拆书内容默认在对话交付。
