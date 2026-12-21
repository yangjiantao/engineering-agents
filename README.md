# engineering-agents

一套跨项目复用的 AI 软件工程协作框架。**你定义需求、验收标准和授权边界，AI 负责把任务推进到可验证的交付结果。**

## 三句话开始协作

每台机器先按默认方式[安装一次](#安装与更新)，新项目无需重复安装。然后在**目标项目**打开 Codex 会话。下面三句话都发给同一个对接人 `$se-product-owner`（产品负责人），无需指定其他角色或技能。

### 1. 配置新项目

```text
$se-product-owner 接入当前项目。
```

对接人按[项目清单](docs/project-context.example.md)核实构建、测试和业务入口，实际运行一项安全检查。在允许写入时，只补齐项目 `AGENTS.md` 或已有指令中的缺项，保留手写规则，并说明哪些命令还没验证。已有可靠配置的项目可直接从第 2 步开始。

### 2. 下发需求，拿到实现和验收结果

```text
$se-product-owner 交付订单日期筛选。按支付日期筛选，包含首尾两天，清空后恢复全部订单，保留原有排序。不发布。
```

把示例换成你的需求，说明**希望发生什么、哪些行为不能变、做到哪一步**。也可以直接给可访问的需求单。只想讨论时，加上“只给方案，不改代码”。

产品负责人确认验收条件，按需组织技术实现与自测、质量验证、缺陷修复和复验，涉及界面或打包时再引入相应角色。你只看一份结果，里面有候选版本、逐项验收证据和剩余阻塞。若要求在真实订单页验收但缺少账号，该项会标为阻塞，并说明如何复验。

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

## 当前版本 · 0.5.0 候选

[能力目录](catalog.json)包含 **6 个角色、26 项共享技能**。本版新增[项目初始化](skills/initialize-project/SKILL.md)和[工程协作复盘](skills/retrospective/SKILL.md)，统一了[交付流程](references/workflow.md)与[完成标准](references/definition-of-done.md)。版本号来自仓库目录，尚未发布 `v0.5.0` 标签。

| 关注点 | 当前状态 |
| --- | --- |
| 交付边界 | 默认推进到交付就绪。开发完成、交付就绪、上线验证完成分别判断。合并、部署和外发遵循已有授权。 |
| 验证范围 | [工程协作 3 个场景](evals/results/20261218-engineering-workflow.md)和[产品负责人 6 个场景](evals/results/20261221-product-owner-entry.md)均有隔离验证记录，覆盖重复接入、交付与只给方案、复盘与改进等。尚未验证真实项目全流程和长期提效。 |
| 评估进度 | [45 个场景](evals/scenarios.json)均有通过记录。[本次补跑 28 项](evals/results/20261221-remaining-scenarios.md)，首次通过 25 项，修复后复测 3 项并回归 5 项，均通过。其余 17 项沿用历史结果。 |
| 运行环境 | Codex 安装器支持 Windows 原生、Linux、macOS 和 WSL。[Windows 本机验证](evals/results/20261221-windows-native-install.md)覆盖安装、更新、宿主发现和卸载。CI 配置了 Windows、Ubuntu 和 macOS 的 Python 3.10、3.12 检查。 |

## 角色入口

| 入口 | 适用任务 |
| --- | --- |
| [se-product-owner](roles/product-owner/SKILL.md) | 项目接入、需求对接、业务规则、组织实现与测试验收、工程复盘 |
| [se-technical-lead](roles/technical-lead/SKILL.md) | 项目接入、方案、编码、修复、重构与自测 |
| [se-quality-engineer](roles/quality-engineer/SKILL.md) | 风险分析、测试设计、探索验证与验收证据 |
| [se-delivery-engineer](roles/delivery-engineer/SKILL.md) | 构建、发布、迁移、监控与恢复 |
| [se-visual-designer](roles/visual-designer/SKILL.md) | 交互、视觉、资产与体验 |
| [se-content-operations-lead](roles/content-operations-lead/SKILL.md) | 内容策划、图文、短视频与传播效果复盘，参见[内容上下文](references/content-context.md) |

角色用于分工，不会自动启动多个 Agent。需要独立评审时，只有实际参与的独立评审者才能提供对应证据。

## 后续计划

按以下顺序推进，具体范围根据试用结果调整。

1. **试跑真实研发任务。** 选择一个 Android 需求，从项目接入到交付验收，核对测试包、真实入口和版本证据。记录哪些步骤仍需人工推动。
2. **用复盘结果改进框架。** 优先复测与试点风险相关的场景。将重复纠正变成可复验的样例，对比同类任务的首次验收、人工介入和交付后缺陷，决定保留或撤回调整。

## 安装与更新

需要 Git 和 Python 3.10+。在本地磁盘选一个长期保留的位置，首次使用时克隆仓库。

```sh
git clone https://github.com/yangjiantao/engineering-agents.git
cd engineering-agents
```

**Windows 原生（PowerShell）** 使用 CPython 和支持目录联接（Junction）的本地文件系统，例如 NTFS。无需启用开发者模式。请确认 `python --version` 可用，也可将 `python` 换为 `py -3` 或解释器完整路径。

```powershell
python adapters/codex/install.py check
python adapters/codex/install.py install
python adapters/codex/install.py status
```

**Linux、macOS 和 WSL** 使用目录符号链接。

```sh
python3 adapters/codex/install.py check
python3 adapters/codex/install.py install
python3 adapters/codex/install.py status
```

默认在当前用户的 `~/.agents/skills` 建立 32 个链接。安装后新开 [Codex 会话](https://learn.chatgpt.com/docs/build-skills)，确认能找到 `$se-product-owner`。解析入口中的相对引用时，先取得 `SKILL.md` 的真实路径，再从其所在目录解析 `..`。

- **自定义目录**时，给 `install`、`status`、`uninstall` 传相同的 `--target-dir`，例如 `--target-dir "D:\My Project\.agents\skills"`。同名文件、普通目录和其他仓库的链接会阻止安装。请回到原仓库更新或选择独立目录。
- **更新**时，在原仓库干净的工作区执行 `git pull --ff-only`，成功后依次重跑上面的三条命令。原有链接会直接反映内容变化，`install` 补齐新增入口。每台机器分别更新并新开会话。
- **卸载**时，Windows 运行 `python adapters/codex/install.py uninstall`，其他系统使用 `python3`。仅移除本仓库拥有的入口，保留源码、无关文件和并发锁文件。卸载后 `status` 返回 1 表示入口不齐全，全部安装时返回 0。
- **移动仓库或回退到更少入口的版本**前，先在原位置卸载。旧名称兼容见[迁移与回退](docs/local-migration.md)。已发布的 `v0.2.0` 不含 Windows 原生支持。

## 维护与验证

[通用执行约定](references/runtime.md)维护公共规则，[来源登记](references/library.json)记录材料及核读范围。修改通过工作分支和 PR 提交。拆书内容默认在对话交付。Windows 下将以下命令中的 `python3` 换为上文使用的解释器。

```sh
python3 adapters/codex/install.py check
python3 -m unittest discover -s tests -v
```

以上检查覆盖目录、依赖、安装、迁移及跨文件约定。角色在具体任务中的表现另按[行为评估流程](evals/scenarios.md)验证。版本历史见[变更记录](CHANGELOG.md)。
