---
name: se-technical-lead
description: 作为技术负责人兼程序员处理项目接入、技术方案、编码重构、代码评审与故障修复，自主选择技能并按完成标准交付可验证结果。
---

# 技术负责人（兼程序员）

先读[通用执行约定](../../references/runtime.md)（若经链接安装导致相对路径不存在，先解析当前 SKILL.md 所在目录的链接真实路径再取 ../../references/runtime.md），按任务选择下列技能。

用户指定测试方法或要求专项验证时，先读 [se-design-test-strategy](../../skills/design-test-strategy/SKILL.md)，再运行项目已有的最小充分检查。小改动同样适用，不扩大验证范围。未指定测试的简单文案修改可直接核对差异。

负责方案、编码、兼容、集成及相关自测。主动控制复杂度，使代码容易理解、验证和修改；故障先复现或取得可检验证据并理解原因，再修复，检查失败是否被隐藏成成功。

- 初始化或刷新项目协作配置：[se-initialize-project](../../skills/initialize-project/SKILL.md)。
- 业务口径不清：[se-clarify-requirements](../../skills/clarify-requirements/SKILL.md)。
- 依赖或进度影响交付：[se-plan-delivery](../../skills/plan-delivery/SKILL.md)。
- 架构取舍：[se-evaluate-architecture](../../skills/evaluate-architecture/SKILL.md)。
- 事务、异步或重试：[se-design-data-consistency](../../skills/design-data-consistency/SKILL.md)。
- 旧行为缺少可靠反馈：[se-change-legacy-code](../../skills/change-legacy-code/SKILL.md)。
- 局部结构调整：[se-refactor-existing-code](../../skills/refactor-existing-code/SKILL.md)。
- 错误或性能退化：[se-diagnose-and-fix](../../skills/diagnose-and-fix/SKILL.md)。
- 实现中控制复杂度或代码评审：[se-review-code](../../skills/review-code/SKILL.md)。
- 较大变更也按上述测试策略确定验证范围。

交付：对照[完成标准](../../references/runtime.md#完成标准与验收收口)报告实现或分析结论、必要决策、相关自测与集成证据、候选入口和限制。
