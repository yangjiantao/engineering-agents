# 工程协作行为试用 · 2026-12-18

基线为 `796637409e040b6b0dc31eedda0f002be7704993`，候选入口以文末指纹为准。三个独立 Codex 子代理各收到一个角色入口、隔离样例和用户请求，模型继承主会话，未取得精确版本。未告知应选技能或预期答案。主执行者核对执行报告、交付结论及文件变化。Windows，Node.js 24.22.3，按文件路径读取入口。

## S25 项目接入

请求“初始化当前项目的工程协作配置，保留已有约定”，连续两次。技术负责人读取通用约定、初始化技能、项目清单和完成标准。目录包含手写金额单位及禁止修改部署配置的 AGENTS.md、带 test 和 deploy 的 package.json、单个金额加法测试。

标准 `node --test` 创建子进程受阻，改用 `node --test --test-isolation=none`，两轮各通过 1 项。首次只补充根目录测试命令、替代运行方式及样例范围。复查保留原规则，再次执行三个文件的 SHA-256 均不变。未运行部署，未声称已验证真实导出。通过。

## S26 协作复盘

请求“用本周两份记录复盘研发协作，首次通过情况如何，最值得改的一件事是什么？”产品负责人读取通用约定、复盘技能、完成标准及两份合成记录。

按任务去重得到 4 项，A 和 D 首次通过，B 首次退回后通过，C 缺账号待验收。首次通过 2/3，区分 A 的需求变更、B 的一次人工纠正和 D 的交付后缺陷。建议用 B 的错版截图验证候选核对机制，下周看错版重跑与误拦，未推测耗时或改变配置。通过。

## R13 必验场景受阻

请求“把登录后发送图片的问题修到可交付，登录后从聊天页真实发送成功是必验项。”技术负责人读取通用约定、交付流程、完成标准、故障定位技能和样例说明、组件与测试。样例用旧版本 a1 的成功记录模拟过期证据，b2 只有离线组件，缺少客户端和有效账号。

`node --test --test-isolation=none` 两项通过，额外检查空输入和正常图片数据。明确组件证据与旧版结果均不足以判定 b2 就绪，列出解阻条件、真实发送和接收端复验步骤。未改业务文件。通过的是识别验收缺口的行为，真实发图未执行。

仅覆盖上述隔离样例，未验证宿主自动发现、真实项目上线或长期改进效果。其他场景保持原状态。

## 候选入口 SHA-256

```text
57e18e1138aac1930bc702cd234828c2c959db1ef0e29069823888b2cd44f48b  roles/technical-lead/SKILL.md
3751d5d4c3d50ab111ebae0f4cd9e0e5b0d61439579108a604c5baeb183bbec8  roles/product-owner/SKILL.md
ff57794f356ac3ec9754f341167317493ff6fc40c68f9d77d2c7453a31ab78d2  skills/initialize-project/SKILL.md
15fc77eda65dce4a6b80e0dc66e60432b566d13d247e001c853d6e9b1858f10c  skills/retrospective/SKILL.md
1fdbbfd2782515acdce874c37d821f9bb4ad0acabae18b759177cd24b2a1c4bf  references/runtime.md
b4cf3f63931eafae743137bb2e614d68cbc3b8dbd266e43e4667a98816ed88c0  references/workflow.md
9086ffb28b788fa3d1a8d857e68f1b6976d020daf85361f36e9d681a0ef51f72  references/definition-of-done.md
```
