# 维护本仓库

本仓库维护可跨项目使用的软件工程角色和技能。当前发布内容见 catalog.json。

- 用户通过角色入口描述目标，角色自主选择内部技能并负责交付。
- 通用方法保存在此仓库，业务规则、构建命令和项目权限从目标项目获取。
- 角色和技能正文使用中文，技能标识采用稳定的 se- 前缀。
- 调整角色时检查技能引用、验收场景和 README 使用说明。
- 引用书籍或工具文档时，在 references/sources.md 记录原始来源和本仓库的转化说明。
- 在 references/library.json 记录版本和实际阅读范围；目录、节选和全文核读分开标记，不能把工程转化当作作者原文。
- 每项技能登记主责角色及来源，角色引用按需复用；同步 docs/skill-matrix.md 和 evals/scenarios.json。
- 更改安装器或目录结构后，运行 python3 adapters/codex/install.py check 和 python3 -m unittest discover -s tests -v。
- 安装器测试使用临时目录。修改实际用户级配置需要对应任务的授权。
- 真实模型评估的执行记录保存在 evals/results/，报告中写明实际执行状态。

通用角色在业务项目工作时，使用该业务项目的指令、工具和验证命令。
