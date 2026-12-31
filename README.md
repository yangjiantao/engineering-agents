# engineering-agents

一套跨项目复用的 AI Agent 协作与提效框架。**你定义需求、验收标准和授权边界，AI 负责把任务推进到可验证的交付结果。**

## 三句话开始协作

每台机器先按默认方式[安装一次](#安装与更新)，新项目无需重复安装。然后在**目标项目**打开支持 Agent Skills 的 AI 工具会话（见[多宿主接入说明](adapters/hosts.md)）。下面三句话都发给同一个对接人 `se-product-owner`（产品负责人，如在 Codex 中可写 `$se-product-owner`），无需指定其他角色或技能。

### 1. 配置新项目

```text
$se-product-owner 接入当前项目。
```

对接人按[项目清单](docs/project-context.example.md)核实构建、测试和业务入口，实际运行一项安全检查。在允许写入时，只补齐项目 `AGENTS.md` 或已有指令中的缺项，保留手写规则，并说明哪些命令还没验证。已有可靠配置的项目可直接从第 2 步开始。

### 2. 下发需求，拿到实现和验收结果

```text
$se-product-owner 交付列表日期筛选。按完成日期筛选，包含首尾两天，清空后恢复全部记录，保留原有排序。不发布。
```

把示例换成你的需求，说明**希望发生什么、哪些行为不能变、做到哪一步**。也可以直接给可访问的需求单。只想讨论时，加上“只给方案，不改代码”。

产品负责人确认验收条件，按需组织技术实现与自测、质量验证、缺陷修复和复验，涉及界面或打包时再引入相应角色。你只看一份结果，里面有候选版本、逐项验收证据和剩余阻塞。若要求在实际界面验收但缺少账号，该项会标为阻塞，并说明如何复验。

### 3. 快速复盘

```text
$se-product-owner 复盘。
```

默认复盘当前任务，给出关键证据、最值得改的一件事和下次验证办法。跨任务可说 `$se-product-owner 复盘本周的工程协作。` 只使用获准且可访问的记录。

复盘默认只给建议。确认措施后，可接着说 `$se-product-owner 落实刚才的改进，仅限当前项目。` 对接人会执行并复验，长期效果留待后续复盘核对。

## 项目目标

- **减少重复交代。** 首次接入时从项目中核实构建、测试和业务入口，保留已有约定。换项目时复用工作方法，业务规则和权限由目标项目提供。
- **减少逐步催办。** AI 按风险选择必要的实现、检查、修复和复验步骤。遇到影响结果的业务分歧、权限限制或无法自行解除的阻塞时，再请你决定。
- **让交付可核查。** 每项必验条件都要能追溯到当前候选版本的实际结果。复盘时用返工、人工纠正和交付后缺陷判断协作是否改善。

## 核心与扩展

[核心 1.0.0 候选](catalog.json) 默认安装 **5 个角色、19 项技能**，遵循开放的 `SKILL.md` 规范，与具体 AI 工具解耦。共享方法只规定如何组织、执行、验证与改进任务。具体需求、命令、数据和权限从目标项目读取。领域专项扩展分区维护于 [扩展目录](extensions/README.md)，通过 [扩展安装接口](docs/extensions.md) 按需安装，也支持安装仓库外的第三方扩展目录。

[行为评估](evals/scenarios.md)覆盖角色选择、交付和边界判断。0.7.0 候选曾通过[主会话配置与全链路委派验证](evals/results/20261221-reasoning.md)及[35 个原有场景复跑与 4 组档位对照](evals/results/20261221-reasoning-regression.md)；0.8.0 候选已完成[新增场景 `S32`–`S34` 与 `S25` 复跑验证](evals/results/20261228-v0.8.0-eval.md)（`R01` 仅完成环境受限观察，保留 0.7.0 证据）；1.0.0 候选已在非 Codex 宿主（Antigravity CLI）完成[新增场景 `S35`–`S36` 跨宿主隔离实测](evals/results/20261231-v1.0.0-eval.md)（其余 40 个场景沿用历史基线）。结论限于[登记表](evals/scenarios.json)所列场景、宿主及对应候选。

## 角色入口

| 入口 | 适用任务 |
| --- | --- |
| [se-product-owner](roles/product-owner/SKILL.md) | 项目接入、需求对接、业务规则、组织实现与测试验收、工程复盘 |
| [se-technical-lead](roles/technical-lead/SKILL.md) | 项目接入、方案、编码、修复、重构与自测 |
| [se-quality-engineer](roles/quality-engineer/SKILL.md) | 风险分析、测试设计、探索验证与验收证据 |
| [se-delivery-engineer](roles/delivery-engineer/SKILL.md) | 构建、发布、迁移、监控与恢复 |
| [se-visual-designer](roles/visual-designer/SKILL.md) | 交互、视觉、资产与体验 |

角色用于分工，不会自动启动多个 Agent。需要独立评审时，只有实际参与的独立评审者才能提供对应证据。

## 推理档位

主会话保持宿主支持的较高推理能力，负责最终决策和验收。简单任务直接完成。实际委派时按[通用推理与验收原则](references/reasoning.md)逐项选档，具体宿主参数映射见[多宿主接入说明](adapters/hosts.md)（如 [Codex 适配说明](adapters/codex/README.md)）。不会为了省额度省略验证或放宽验收标准。

技能安装只建立链接，不会写个人设置、修改其他项目或切换已运行的会话。若目标项目已有合适默认值，无需额外操作。以下请求适用于需要补齐宿主项目级默认值的其他项目。

```text
$se-product-owner 接入当前项目，允许补齐本项目的宿主推理默认值，保留已有设置。
```

新开会话后可在宿主界面核对实际档位。已有显式选择优先。回退时只撤销本次补入的配置项。

## 安装与更新

需要 Git 和 Python 3.10+。在本地磁盘选一个长期保留的位置，首次使用时克隆仓库。

```sh
git clone https://github.com/yangjiantao/engineering-agents.git
cd engineering-agents
```

**Windows 原生（PowerShell）** 使用 CPython 和支持目录联接（Junction）的本地文件系统，例如 NTFS。无需启用开发者模式。请确认 `python --version` 可用，也可将 `python` 换为 `py -3` 或解释器完整路径。

```powershell
python adapters/install.py check
python adapters/install.py install --host agents
python adapters/install.py status --host agents
```

**Linux、macOS 和 WSL** 使用目录符号链接。

```sh
python3 adapters/install.py check
python3 adapters/install.py install --host agents
python3 adapters/install.py status --host agents
```

默认在当前用户的 `~/.agents/skills` 建立 24 个链接（Claude Code 可用 `--host claude` 安装到 `~/.claude/skills`，原 `adapters/codex/install.py` 保留为兼容入口）。安装后新开宿主会话确认能发现 `se-product-owner`，各宿主差异见[多宿主接入说明](adapters/hosts.md)。解析入口中的相对引用时，先取得 `SKILL.md` 的真实路径，再从其所在目录解析 `..`。

- **自定义目录**时，给 `install`、`status`、`uninstall` 传相同的 `--target-dir`（显式传入时优先于 `--host`），例如 `--target-dir "D:\My Project\.agents\skills"`。同名文件、普通目录和其他仓库的链接会阻止安装。请回到原仓库更新或选择独立目录。
- **从 0.6.0 之前的版本升级**时，先在旧版本回退此前做的旧名迁移，再使用旧安装器执行 `uninstall`。核心目录缩小后新版无法按旧清单识别已移出的入口。保留原仓库和备份以便恢复。
- **常规更新**时，在原仓库干净的工作区执行 `git pull --ff-only`，成功后依次重跑上面的三条命令。原有链接会直接反映内容变化，`install` 补齐新增入口。每台机器分别更新并新开会话。
- **卸载**时，Windows 运行 `python adapters/install.py uninstall`，其他系统使用 `python3`。仅移除本仓库拥有的入口，保留源码、无关文件和并发锁文件。卸载后 `status` 返回 1 表示入口不齐全，全部安装时返回 0。
- **移动仓库或回退到更少入口的版本**前，先在原位置卸载。旧版迁移工具仅保留在历史提交中。已发布的 `v0.2.0` 不含 Windows 原生支持。

## 维护与验证

[通用执行约定](references/runtime.md)维护公共规则，[来源登记](references/library.json)记录材料及核读范围。修改通过工作分支和 PR 提交。拆书内容默认在对话交付。Windows 下将以下命令中的 `python3` 换为上文使用的解释器。

```sh
python3 adapters/install.py check
python3 -m unittest discover -s tests -v
```

以上检查覆盖目录、依赖、安装、推理约定、工具解耦及[核心边界](docs/extensions.md#核心边界)。角色在具体任务中的表现另按[行为评估流程](evals/scenarios.md)验证。版本历史见[变更记录](CHANGELOG.md)。
