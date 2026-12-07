# 技能归属与复用

主责维护方法和判断标准，其他角色按任务复用。一次任务由入口角色推进；协作采用[共同约定](../references/collaboration.md)。机器定义见 [catalog.json](../catalog.json)。

| 技能 | 主责 | 其他使用角色 | 来源 |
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
| [风险驱动的测试策略](../skills/design-test-strategy/SKILL.md) | 质量工程师 | 技术负责人（兼程序员） | [B11](../references/sources.md#b11)、[B06](../references/sources.md#b06)、[B03](../references/sources.md#b03)、[B07](../references/sources.md#b07)、[E01](../references/sources.md#e01)、[B02](../references/sources.md#b02) |
| [探索测试与风险发现](../skills/exploratory-testing/SKILL.md) | 质量工程师 | — | [B12](../references/sources.md#b12)、[B11](../references/sources.md#b11) |
| [构建与交付流水线](../skills/build-delivery-pipeline/SKILL.md) | 交付工程师 | — | [B06](../references/sources.md#b06)、[B11](../references/sources.md#b11)、[E01](../references/sources.md#e01) |
| [发布、迁移与恢复](../skills/release-and-recover/SKILL.md) | 交付工程师 | — | [B06](../references/sources.md#b06)、[B08](../references/sources.md#b08)、[B15](../references/sources.md#b15)、[E01](../references/sources.md#e01) |
| [服务可靠性与事件响应](../skills/operate-service-reliability/SKILL.md) | 交付工程师 | — | [B15](../references/sources.md#b15)、[B07](../references/sources.md#b07) |
| [用户流程与界面状态设计](../skills/design-user-flows/SKILL.md) | 美术设计师（含 UI／交互） | — | [B13](../references/sources.md#b13)、[B04](../references/sources.md#b04) |
| [视觉体系与美术资产交付](../skills/design-visual-system/SKILL.md) | 美术设计师（含 UI／交互） | — | [B14](../references/sources.md#b14)、[B13](../references/sources.md#b13)、[W01](../references/sources.md#w01)、[E01](../references/sources.md#e01) |
| [可用性与可访问性验证](../skills/validate-usability/SKILL.md) | 美术设计师（含 UI／交互） | 产品负责人、质量工程师 | [B13](../references/sources.md#b13)、[B11](../references/sources.md#b11)、[W01](../references/sources.md#w01) |
| [游戏策划与数值验证](../skills/design-gameplay-and-balance/SKILL.md) | 产品负责人 | — | [E01](../references/sources.md#e01) |
| [微信小游戏启动优化](../skills/wechat-minigame-startup/SKILL.md) | 技术负责人（兼程序员） | — | [E02](../references/sources.md#e02) |
| [微信小程序与小游戏发布](../skills/release-wechat/SKILL.md) | 交付工程师 | — | [E01](../references/sources.md#e01)、[W02](../references/sources.md#w02) |
| [Android 构建与发布](../skills/release-android/SKILL.md) | 交付工程师 | — | [E01](../references/sources.md#e01)、[W03](../references/sources.md#w03) |

## 选择与维护

2026-12-07 的[《人月神话》专题](../references/mythical-man-month.md)加强了“工作拆解与交付计划”和“架构与设计取舍”：增加有条件的资源调整、里程碑证据、概念一致性、复杂度约束，以及原型与产品切片的区分。角色与技能数量保持不变；质量和设计角色通过既有验证及设计方法参与。

同日的[《代码大全》第 2 版专题](../references/code-complete-2.md)加强“代码评审与构建质量”“故障定位与修复”和“风险驱动的测试策略”：在实现过程中按风险检查契约、职责、状态、错误语义及独立预期，性能改进依赖测量。详细检查按需加载，仍保留 5 个角色和 21 项技能。

- 同一种方法只维护一份；角色按观察读取技能，catalog 不是确定性调度引擎。
- 五个角色不等于五个并行 Agent；只有实际独立执行才报告独立评审。
- 通用方法在此维护，项目业务规则、命令、环境和权限从目标项目获取。
- 书籍材料、官方接口与项目经验分开登记；经验不自动成为平台规则。
- 旧入口只转接统一定义，不继续保存另一套工作流；见[迁移说明](local-migration.md)。
