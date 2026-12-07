# engineering-agents

面向小团队的共享软件工程角色与技能。当前候选版本 **0.3.0**，配置 **5 个角色、21 项共享技能**。用户选择负责目标的角色，直接描述需求；角色按实际问题读取内部技能并完成实现、设计、验证或交付。

## 角色与技能

| 用户入口 | 主要能力 |
| --- | --- |
| [产品负责人](roles/product-owner/SKILL.md) | 需求澄清、验收、优先级、变更与影响追踪 |
| [技术负责人（兼程序员）](roles/technical-lead/SKILL.md) | 架构、编码、旧系统改动、重构、故障修复、数据一致性与评审 |
| [质量工程师](roles/quality-engineer/SKILL.md) | 风险驱动测试、探索、质量证据与验收建议 |
| [交付工程师](roles/delivery-engineer/SKILL.md) | 构建流水线、环境、发布、数据迁移、恢复与运行可靠性 |
| [美术设计师（含 UI／交互）](roles/visual-designer/SKILL.md) | 用户流程、视觉体系、组件、美术资产与体验验证 |

查看[角色职责](docs/roles.md)、[21 项技能分配](docs/skill-matrix.md)和[贯穿生命周期的案例](docs/lifecycle-example.md)。同一技能可被多个角色使用，定义只维护一份。

新增[游戏策划与数值](skills/design-gameplay-and-balance/SKILL.md)、[微信小游戏启动优化](skills/wechat-minigame-startup/SKILL.md)、[微信发布](skills/release-wechat/SKILL.md)和[Android 发布](skills/release-android/SKILL.md)。本机旧角色与项目技能的迁移见[维护源与迁移说明](docs/local-migration.md)。

## 书籍依据与阅读状态

[逐书拆解表](references/book-notes.md)覆盖《人月神话》及本轮列出的 7 本书，保留此前 2 本，另补充质量、设计与可靠性方向 5 本，共 15 本。

**尚未完成这些书的逐章全文通读。** 本版依据作者、出版社的目录、介绍及可访问片段；每本书的实际范围、访问失败与缺口见[来源记录](references/sources.md)和[阅读覆盖](docs/reading-coverage.md)。目录只证明主题存在。技能步骤、角色分工和案例是本仓库的工程转化，不能当作作者原文。

2026-12-07 增加[《人月神话》专题拆解](references/mythical-man-month.md)：核对原著指定章节及作者在 1995 年的修正，加强交付计划和架构取舍两项技能，包含小团队案例、五角色分工与实际阅读记录。

同日增加[《代码大全》第 2 版专题](references/code-complete-2.md)：基于正式试读与公开预览，提炼构建质量、错误处理、验证和性能测量方法，加强 3 项既有技能。技术负责人可在实现中按需使用构建检查，评审任务仍交付有依据的发现。

## 在 Codex 中使用

当前适配支持 Linux、macOS，以及 WSL 中运行的 Codex，需要 Git 与 Python 3.10+。安装器只使用 Python 标准库。客户端需支持发现 `~/.agents/skills` 中的技能目录链接，加载规则见[官方文档](https://learn.chatgpt.com/docs/build-skills)。

将仓库克隆到长期保留的位置，再安装：

```bash
git clone https://github.com/yangjiantao/engineering-agents.git
cd engineering-agents
python3 adapters/codex/install.py check
python3 adapters/codex/install.py install
python3 adapters/codex/install.py status
```

安装器在 `~/.agents/skills/` 创建 26 个 `se-` 前缀的目录链接，指向本仓库，保留其他技能。遇到同名内容会停止并列出冲突，请先检查其内容和来源。安装与卸载使用目标目录中的 `.engineering-agents.lock` 串行执行，该文件会保留。

在业务项目新开 Codex 会话，选择角色，或首次明确指定：

```text
请使用 $se-technical-lead 作为程序员，给订单列表增加日期筛选，完成实现和验证。
```

其他入口为 `$se-product-owner`、`$se-quality-engineer`、`$se-delivery-engineer`、`$se-visual-designer`。用户无需决定内部技能。角色是当前 Agent 的工作方法，并不自动启动五个 Agent，也不自动获得生产权限或外发消息权限。

把[项目上下文示例](docs/project-context.example.md)中的适用内容合并到业务项目的 `AGENTS.md`，填写真实业务规则、入口、验证命令和环境约定。安装器不会写入业务项目。

## 一处更新，多个项目复用

同一机器、同一用户、共享该技能目录的项目读取同一份本地定义。更新文件后链接即指向新内容；客户端可能缓存已加载文本，应在任务结束后更新并新开会话。

在共享仓库中确认工作区没有未提交改动，再执行：

```bash
git pull --ff-only
python3 adapters/codex/install.py check
python3 adapters/codex/install.py install
```

从 v0.1.0 更新时，已有技术负责人和两项技能保留稳定标识，重新安装会添加其余条目。安装是幂等操作。

GitHub 集中保存版本，每台机器仍需同步各自的本地仓库；此方案没有后台自动更新服务。其他编码工具需要按其协议添加适配器。项目已有同名技能时先处理加载冲突。

## 固定版本、回退与卸载

固定已发布的 v0.2.0 可在干净工作区切换到 `v0.2.0`，再检查、安装并新开会话。候选版本在合并发布前按明确提交固定；不要假定 `v0.3.0` 标签已经存在。**回退到条目更少的版本前，应先用当前版卸载**，避免留下新版本新增的链接。例如：

```bash
python3 adapters/codex/install.py uninstall
git switch --detach v0.1.0
python3 adapters/codex/install.py check
python3 adapters/codex/install.py install
```

恢复跟随主分支时执行 `git switch main`，再执行上述更新命令。

```bash
python3 adapters/codex/install.py status
python3 adapters/codex/install.py uninstall
```

卸载只移除指向当前仓库且在当前 `catalog.json` 登记的链接，保留其他来源的同名内容。移动或删除共享仓库前，在原位置卸载，再从新位置安装。已失效的旧链接需确认目标后清理。删除目录条目时应记录迁移步骤。

`install`、`status`、`uninstall` 支持 `--target-dir /absolute/path/to/skills`。该目录须由客户端配置为加载位置，安装器不会代为修改客户端配置。

## 验证

```bash
python3 adapters/codex/install.py check
python3 -m unittest discover -s tests -v
```

检查覆盖目录、安装边界、升级、角色技能引用、来源与验收场景关联、相对文件链接；CI 在 Linux、macOS 和 Python 3.10、3.12 上运行。安装器采用本仓库的单行 `name`／`description` 元数据约定，不承担完整 YAML 解析。

[38 个角色行为场景](evals/scenarios.md)中，4 项新增场景已完成独立决策试用，34 项未运行，范围见[执行记录](evals/results/20261205-skill-migration.md)。试用没有执行真实应用或平台操作。静态检查和安装测试通过，只能证明这些相应检查通过，不能证明模型已经会正确选择技能或真实项目交付质量达标。

## 目录

```text
roles/         五个用户入口、职责与协作方式
skills/        21 项按任务组织的共享方法
adapters/      编码工具安装适配
references/    书籍拆解、来源与实际阅读记录
docs/          角色矩阵、交接案例、项目上下文
evals/         待执行的真实模型验收场景
tests/         安装器和跨文件契约检查
catalog.json   版本、角色、技能、主责与来源登记
```
