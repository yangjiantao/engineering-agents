# 技能归属与复用

主责指维护该方法与判断标准的角色；其他角色可复用同一份技能。一次任务仍由用户选定的入口角色负责推进。机器定义见 [catalog.json](../catalog.json)。

| 技能 | 主责角色 | 其他使用角色 | 资料依据 |
| --- | --- | --- | --- |
| [故障定位与修复](../skills/diagnose-and-fix/SKILL.md) | 技术负责人（兼程序员） | 质量工程师、交付工程师 | [B09](../references/sources.md#b09)、[B02](../references/sources.md#b02)、[B10](../references/sources.md#b10) |
| [既有代码重构](../skills/refactor-existing-code/SKILL.md) | 技术负责人（兼程序员） | — | [B10](../references/sources.md#b10)、[B03](../references/sources.md#b03)、[B05](../references/sources.md#b05) |
| [需求澄清与验收定义](../skills/clarify-requirements/SKILL.md) | 产品负责人 | 技术负责人（兼程序员）、质量工程师、美术设计师（含 UI／交互） | [B04](../references/sources.md#b04)、[B09](../references/sources.md#b09) |
| [需求变更与影响追踪](../skills/manage-requirement-change/SKILL.md) | 产品负责人 | — | [B04](../references/sources.md#b04)、[B06](../references/sources.md#b06) |
| [工作拆解与交付计划](../skills/plan-delivery/SKILL.md) | 技术负责人（兼程序员） | 产品负责人、交付工程师 | [B01](../references/sources.md#b01)、[B04](../references/sources.md#b04)、[B09](../references/sources.md#b09) |
| [架构与设计取舍](../skills/evaluate-architecture/SKILL.md) | 技术负责人（兼程序员） | — | [B07](../references/sources.md#b07)、[B05](../references/sources.md#b05)、[B01](../references/sources.md#b01)、[B02](../references/sources.md#b02) |
| [数据与一致性设计](../skills/design-data-consistency/SKILL.md) | 技术负责人（兼程序员） | — | [B08](../references/sources.md#b08)、[B06](../references/sources.md#b06) |
| [代码评审与构建质量](../skills/review-code/SKILL.md) | 技术负责人（兼程序员） | — | [B02](../references/sources.md#b02)、[B05](../references/sources.md#b05)、[B09](../references/sources.md#b09) |
| [旧系统安全改动](../skills/change-legacy-code/SKILL.md) | 技术负责人（兼程序员） | — | [B03](../references/sources.md#b03)、[B10](../references/sources.md#b10)、[B04](../references/sources.md#b04) |
| [风险驱动的测试策略](../skills/design-test-strategy/SKILL.md) | 质量工程师 | 技术负责人（兼程序员） | [B11](../references/sources.md#b11)、[B06](../references/sources.md#b06)、[B03](../references/sources.md#b03)、[B07](../references/sources.md#b07) |
| [探索测试与风险发现](../skills/exploratory-testing/SKILL.md) | 质量工程师 | — | [B12](../references/sources.md#b12)、[B11](../references/sources.md#b11) |
| [构建与交付流水线](../skills/build-delivery-pipeline/SKILL.md) | 交付工程师 | — | [B06](../references/sources.md#b06)、[B11](../references/sources.md#b11) |
| [发布、迁移与恢复](../skills/release-and-recover/SKILL.md) | 交付工程师 | — | [B06](../references/sources.md#b06)、[B08](../references/sources.md#b08)、[B15](../references/sources.md#b15) |
| [服务可靠性与事件响应](../skills/operate-service-reliability/SKILL.md) | 交付工程师 | — | [B15](../references/sources.md#b15)、[B07](../references/sources.md#b07) |
| [用户流程与界面状态设计](../skills/design-user-flows/SKILL.md) | 美术设计师（含 UI／交互） | — | [B13](../references/sources.md#b13)、[B04](../references/sources.md#b04) |
| [视觉体系与美术资产交付](../skills/design-visual-system/SKILL.md) | 美术设计师（含 UI／交互） | — | [B14](../references/sources.md#b14)、[B13](../references/sources.md#b13)、[W01](../references/sources.md#w01) |
| [可用性与可访问性验证](../skills/validate-usability/SKILL.md) | 美术设计师（含 UI／交互） | 产品负责人、质量工程师 | [B13](../references/sources.md#b13)、[B11](../references/sources.md#b11)、[W01](../references/sources.md#w01) |

## 选择与共享原则

- 用任务风险和观察结果决定调用，不把所有书的观点塞进每次对话。
- 一个技能只有一份实现，角色通过名称引用；主责角色不独占技能。
- 角色向宿主说明何时读取技能。catalog.json 是登记与安装依据，不是确定性的调度引擎。
- 具体业务目标、命令、环境与权限留在业务仓库；共享仓库保持通用。
- 五个角色不等于五个并行 Agent。只有实际执行了独立评审或委派，才报告存在独立参与者。
- 来源只支持注明范围。所有技能工作流和案例都属于本仓库的工程转化。
