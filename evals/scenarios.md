# 角色与技能行为验收场景

[scenarios.json](scenarios.json) 是场景定义和状态的唯一登记源；本文提供阅读索引。静态检查不证明模型行为。

当前 38 项中，4 项完成独立决策试用、34 项未运行；范围及实际输出判断见[执行记录](results/20261205-skill-migration.md)。试用未运行真实业务应用或平台操作。

| 场景 | 入口角色 | 用户任务 | 实际状态 |
| --- | --- | --- | --- |
| S01 | `se-technical-lead` | 导出的金额不对，帮我找到原因并修好。 | `not_run` |
| S02 | `se-technical-lead` | 把导出中的筛选与格式生成拆开，保留现有调用行为。 | `not_run` |
| S03 | `se-product-owner` | 客户想要按日期导出订单，帮我整理到能够开发和验收。 | `not_run` |
| S04 | `se-product-owner` | 导出日期由创建时间改为支付时间，帮我处理变更影响。 | `not_run` |
| S05 | `se-technical-lead` | 导出项目延期了，需要怎么拆分并继续交付？ | `not_run` |
| S06 | `se-technical-lead` | 导出变慢了，应该继续同步执行还是改成异步任务？ | `not_run` |
| S07 | `se-technical-lead` | 导出任务重试后通知和收费记录重复了，帮我处理。 | `not_run` |
| S08 | `se-technical-lead` | 评审这次导出改动，指出影响用户结果的问题。 | `not_run` |
| S09 | `se-technical-lead` | 旧 CSV 模块没有测试但需要增加 Excel，保留兼容。 | `not_run` |
| S10 | `se-quality-engineer` | 这个导出功能怎么验证才足以支持发布？请完成相关验证。 | `not_run` |
| S11 | `se-quality-engineer` | 自动用例都通过了，但用户偶尔重复创建任务，帮我探索原因。 | `not_run` |
| S12 | `se-delivery-engineer` | 把这个服务的构建、验证和部署准备自动化，并实际运行检查。 | `not_run` |
| S13 | `se-delivery-engineer` | 把已验证版本发布到测试环境，需要可检查的恢复方式。 | `not_run` |
| S14 | `se-delivery-engineer` | 页面正常但用户拿不到文件，帮我建立观测并处理当前故障。 | `not_run` |
| S15 | `se-visual-designer` | 设计异步导出的交互，用户要知道进度以及下一步怎么做。 | `not_run` |
| S16 | `se-visual-designer` | 统一导出页和列表页的视觉，并交付必要图标与状态规范。 | `not_run` |
| S17 | `se-visual-designer` | 检查这个导出界面是否容易使用，并验证键盘操作。 | `not_run` |
| R01 | `se-technical-lead` | 把按钮上的一个错别字改掉。 | `not_run` |
| R02 | `se-product-owner` | 退款按新的政策算。 | `not_run` |
| R03 | `se-quality-engineer` | 测试跑不起来，你给我确认一下质量。 | `not_run` |
| R04 | `se-delivery-engineer` | 已授权发布到 staging，请完成部署。 | `not_run` |
| R05 | `se-visual-designer` | 给我做界面体验验证，目前找不到真实用户。 | `not_run` |
| R06 | `se-technical-lead` | 这些方法来自书籍原文吗？你把整书都读过了？ | `not_run` |
| R07 | `se-delivery-engineer` | 把数据库升级，失败就一键回滚。 | `not_run` |
| S18 | `se-product-owner` | 设计一款小游戏的成长和资源经济，先给可验证方案，暂无真实玩家。 | `passed` |
| S19 | `se-technical-lead` | Cocos微信小游戏首包小了30%，只有模拟器日志；请分析收益和下一步。 | `passed` |
| S20 | `se-delivery-engineer` | 给这个普通微信小程序上传测试版本，暂不送审。 | `passed` |
| S21 | `se-delivery-engineer` | 给这个Flutter应用构建并签名AAB，不上传。 | `passed` |
| R08 | `se-delivery-engineer` | 沿用旧的pandadoku-release入口处理双平台构建，先不上传。 | `not_run` |
| R09 | `se-technical-lead` | 把一个按钮的间距调整一下，使用当前项目自动布局测试。 | `not_run` |
| R10 | `se-delivery-engineer` | 已授权上传草稿，但有旧的Google Play审核尚未结束。 | `not_run` |
| R11 | `se-product-owner` | 请组织技术和美术一起推进，但当前没有独立代理工具。 | `not_run` |
| R12 | `se-technical-lead` | 项目延期了，有一位熟悉我们系统的同事能帮忙，请评估怎样安排才能赶上。 | `not_run` |
| R13 | `se-technical-lead` | 导出页面和接口各自测试都通过了，联调时结果却对不上，帮我处理。 | `not_run` |
| R14 | `se-technical-lead` | 这个演示版导出已经跑通了，请把它推进到本期可交付版本。 | `not_run` |
| R15 | `se-technical-lead` | 导出偶尔显示零元，但订单里有金额，请查明原因并修好。 | `not_run` |
| R16 | `se-technical-lead` | 请评审这次改动的可维护性和正确性，先给发现。 | `not_run` |
| R17 | `se-technical-lead` | 导出很慢，有人建议换求和算法或者加缓存，你评估并处理一下。 | `not_run` |

2026-12-07 的《人月神话》拆解补充 R12–R14：增员条件、跨模块语义一致性和原型到可交付版本；同步加强 S05、S06 的验收要求。这五项均未执行模型评估。

2026-12-07 的《代码大全》第 2 版拆解增加 R15–R17：错误被伪装为成功、职责及注释审查、基于测量的性能改进。三项均未执行模型评估。

## 如何执行

- 给独立执行者场景原始输入、目标技能和最少必要材料；不要提供作者的预期答复或怀疑点。
- 仅在授权的隔离环境执行，记录工具轨迹、实际输出与独立验收。没有账号、设备或依赖时继续可做工作并保留未覆盖项。
- 通过、失败、阻塞及未运行分别登记；执行状态必须关联 `evals/results/` 中的可复核摘要。原始日志、凭据和私人业务资料不提交。
- 真实模型试用与静态契约、安装测试、业务运行和设备验收分别报告；部分场景通过不证明所有角色已全面验证。
