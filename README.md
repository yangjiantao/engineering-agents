# engineering-agents

面向小团队的共享软件工程角色与技能。用户向「技术负责人／程序员」说明业务目标或代码问题，角色负责理解、实现、验证与交付，自主决定何时使用内部技能。

首版提供技术负责人角色，以及故障定位与修复、既有代码重构两项技能。通用定义集中维护，业务项目保留自己的业务规则和工程命令。

## 当前配置

| 层次 | 名称 | 定义 |
| --- | --- | --- |
| 用户入口 | 技术负责人（兼程序员） | [角色职责与工作流程](roles/technical-lead/SKILL.md) |
| 内部技能 | 故障定位与修复 | [从复现、假设到修复及验证](skills/diagnose-and-fix/SKILL.md) |
| 内部技能 | 既有代码重构 | [在行为约束下分步改善结构](skills/refactor-existing-code/SKILL.md) |

[小团队角色规划](docs/roles.md)还包括产品负责人、UI／美术设计师、质量工程师和交付运维工程师。后续逐项配置和验证。

## 在 Codex 中使用

当前适配支持 Linux、macOS，以及 WSL 中运行的 Codex，需要 Git 与 Python 3.10+。安装器仅使用 Python 标准库。使用能够发现 `~/.agents/skills` 中技能目录链接的 Codex 客户端，具体加载规则见[官方文档](https://learn.chatgpt.com/docs/build-skills)。

先把仓库克隆到一个长期保留的位置。私有仓库需要当前机器已获 GitHub 访问权限。

```bash
git clone https://github.com/yangjiantao/engineering-agents.git
cd engineering-agents
python3 adapters/codex/install.py check
python3 adapters/codex/install.py install
python3 adapters/codex/install.py status
```

安装器在 `~/.agents/skills/` 创建三个 `se-` 前缀的目录链接，指向此仓库内的定义，保留其他技能。遇到同名内容会停止并列出冲突；先自行检查冲突内容和来源，再决定如何处理。安装与卸载通过目标目录内的 `.engineering-agents.lock` 串行执行，该文件会保留。

在需要开发的业务项目中新开 Codex 会话，选择「技术负责人（程序员）」技能，或首次明确指定角色。

```text
请使用 $se-technical-lead 作为技术负责人，帮我给订单列表增加日期筛选，完成实现和验证。
```

后续直接描述需求或问题即可，例如「导出金额不对，帮我修复」。用户无需选择内部技能。宿主负责发现和调用技能，角色定义负责指导处理方式；无法读取技能时应报告缺口，实际执行质量仍需验证。

将[项目上下文示例](docs/project-context.example.md)中的适用内容合并到业务项目的 `AGENTS.md`，填写真实业务规则、入口、验证命令及环境约定。安装器不会写入业务项目。

## 一处更新，多个项目复用

同一台机器、同一用户、共享这个技能目录的各项目使用同一份仓库定义。已安装的角色或技能文件更新后，链接会指向更新后的内容；客户端可能缓存技能，应在任务结束后更新并新开会话。

在共享仓库中，确认工作区没有未提交改动，再执行：

```bash
git pull --ff-only
python3 adapters/codex/install.py check
python3 adapters/codex/install.py install
```

重新执行安装是幂等操作，也会安装新版目录中新增的条目。新增或删除角色时，在版本说明中记录迁移方式；当前安装器只管理当前 `catalog.json` 列出的条目，不会自动删除已退出目录的旧链接。

GitHub 集中保存版本；每台机器仍需同步自己的本地仓库。此方案没有后台自动更新服务。其他编码工具需要按其加载协议另加适配器。项目若已有同名技能，应先处理加载冲突。

需要固定首版时，可在干净工作区切换到版本标签并重开会话：

```bash
git switch --detach v0.1.0
python3 adapters/codex/install.py check
```

恢复跟随主分支时执行 `git switch main`，再执行上述更新命令。

## 状态与卸载

```bash
python3 adapters/codex/install.py status
python3 adapters/codex/install.py uninstall
```

卸载仅移除指向当前仓库的已登记链接，保留其他来源的同名文件或链接。要移动或删除共享仓库，先在原位置卸载，再从新位置安装。已经失效的旧链接需要确认其目标后手动清理。

可通过 `--target-dir /absolute/path/to/skills` 给 `install`、`status`、`uninstall` 指定其他目录。该目录需要由使用的客户端配置为技能加载位置，脚本不会替客户端配置加载路径。

## 维护与验证

```bash
python3 adapters/codex/install.py check
python3 -m unittest discover -s tests -v
```

目录检查覆盖条目、名称、文件和依赖；安装器测试覆盖幂等安装、冲突保护、失败回滚、并发、共享内容更新和卸载边界。CI 在 Linux、macOS 上运行检查。安装器检查采用本仓库的单行 `name`／`description` 元数据约定，不承担完整 YAML 解析或模型行为验证。

[角色验收场景](evals/scenarios.md)提供真实模型评估输入与通过条件。首版尚未执行这些模型评估，应在具体项目试用后记录效果和缺口。

## 来源与目录

书籍原则及一手来源见[来源说明](references/sources.md)。角色路由、安装方式和执行流程是本仓库的工程设计，引用依据来自作者公开资料、出版社目录及试读。

```text
roles/        用户入口、职责与协作方式
skills/       可复用的具体工作方法
adapters/     各编码工具的安装适配
docs/         团队规划与业务项目上下文示例
references/   可核查来源与转化说明
evals/        角色行为验收场景
tests/        安装器回归测试
catalog.json  版本、条目及依赖
```
