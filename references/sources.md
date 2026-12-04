# 原始资料与工程转化

本仓库的角色、技能流程和示例由项目自行设计。下面记录可公开核查的一手资料及其支持的原则。对书籍的依据来自作者公开材料、出版社目录与公开试读，当前没有逐段核读两本书的全文。仓库中的中文措辞均为概括或工程建议。

| 原始资料 | 可核查的内容 | 本仓库采用方式 |
| --- | --- | --- |
| [《程序员修炼之道》作者提示汇总](https://pragprog.com/tips/) | 易于修改、验证假设、通过反馈了解需求、小步推进、调试与测试 | 技术负责人对上下文、实现、验证和持续推进的要求 |
| [《程序员修炼之道》第 2 版前言](https://media.pragprog.com/titles/tpp20/preface2.pdf) | 各主题自成一体，鼓励在实践中思考、采纳和检验建议 | 按任务使用工作方法，结合项目证据作判断 |
| [Fowler 对重构的定义](https://martinfowler.com/bliki/DefinitionOfRefactoring.html) | 通过结构变换改善设计，并保持可观察行为 | 重构技能的行为约束与目标 |
| [Fowler 的重构工作流程](https://martinfowler.com/articles/workflowsOfRefactoring/fallback.html) | 准备性重构、小步变换、测试反馈、功能开发与重构的工作切换 | 重构步骤及与实现任务的衔接 |
| [《重构》第 4 章公开试读](https://www.oreilly.com/library/view/refactoring-improving-the/9780134757681/ch04.xhtml) | 使用可靠测试发现重构失误 | 验证基线和相关测试要求 |
| [Self Testing Code](https://martinfowler.com/bliki/SelfTestingCode.html) | 自动化反馈，发现缺陷后补充能复现问题的测试 | 故障修复与回归验证 |
| [Fowler 的重构名录](https://refactoring.com/catalog/) | 具体重构手法及简例 | 按结构问题选用适合的变换 |
| [Codex 技能文档](https://learn.chatgpt.com/docs/build-skills) | SKILL.md、技能发现、用户级目录与符号链接 | 当前 Codex 适配和共享安装 |
| [Codex 项目指令](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | 全局和项目指令的加载方式 | 项目约定由业务项目维护 |
| [技能评估方法](https://developers.openai.com/blog/eval-skills) | 通过执行记录与检查衡量技能表现 | evals 中的行为验收场景 |

角色组合、自动选择技能、授权处理、安装器和任务完成规则属于本项目设计。说明这些方案时，应同时记录项目假设、验证证据和限制。
