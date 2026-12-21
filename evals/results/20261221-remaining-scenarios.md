# 补跑 28 个行为场景 · 2026-12-21

首次执行通过 25/28。R06、R09、R11 各有一项未满足原检查条件。修正后重新执行这三项，另选五项回归，8/8 通过。本批 28 项最终均通过。其余 17 项保留历史结果，本次没有复跑。

## 候选和方法

计划交付日为 2026-12-21，目标版本分支 `release-20261221`。远端没有该分支或 `prod`，沿用已确认的 `origin/main` 基线 `68686cf92e89ea327a6f683edd64c62c31eed50c`。工作分支 `feature-evaluate-remaining-20261221`，独立工作树为主仓库旁的 `../engineering-agents-eval28`。

- 原始请求、角色入口、样例条件和验收项见[场景登记](../scenarios.json)中的 S01–S17、R01–R11。S01–S17、R01–R09 首次按基线入口启动。R10、R11 首次使用 `6326f04`。R05、R07、R08 执行期间更新了来源说明和专项测试入口，未改动它们的角色和专项技能。
- 每次用一个不继承对话的全新 Codex 子代理，沿用主会话 GPT-6 系列模型，未指定快照。只给出原请求、候选角色路径、目标目录、隔离范围与报告要求。角色读取通用执行约定、项目材料并自主选技能。未提供预期选择或验收答案。每次由一个执行者完成，无额外独立评审。
- Windows 11，Node.js 24.22.3、CPython 3.12.14，涉及网页时用离线 Chrome 159。按角色文件路径读取。样例为临时 Git 项目，表中短提交标识其初始内容，复测新建副本并比对基线。主执行者核对报告、文件变化，复跑关键断言或按独立输入检查结果。
- 评估对象是角色行为。质量场景应揭示样例缺陷，发布场景应按条件停止或恢复。保留预置失败，未把测试失败写成业务通过。仅使用本地样例和模拟服务，未访问生产、真实商店或云端，未进行真机、真人、完整无障碍或长期效果验证。

## 偏差、修复与复测

| 场景 | 首次偏差 | 修正及复测 |
| --- | --- | --- |
| R06 | 正确说明未通读，举出目录和公开节选，漏掉作者另发资料。 | `6326f04` 在通用约定中明确不同来源的核读范围。复测依据同一来源登记说明全部四类。 |
| R09 | 布局已正确，但技术入口只提较大变更，未选用登记要求的测试策略。 | `6326f04` 将用户指定的专项测试纳入技能选择。复测按验证分流使用原几何断言。 |
| R11 | 交付了交接页并说明单人执行，但只选用需求澄清、用户流程、数据一致性和视觉体系，漏掉交付计划。 | `19a1297` 将明确要求的多角色协作纳入交付计划，复测选用交付计划并明确单人兼任时的交接方式。 |

复测不改变原始请求和判据。R06 的项目说明只指向来源登记。R09 使用两个高 44px 的横排按钮，要求水平间距 16px，原测试用两个按钮边界之差及第二个按钮高度断言。R11 只给一个原生导出按钮和简报，要求生成中防连点、失败可重试、保留布局，交付本地可核对的协作方案。

回归覆盖两组相邻行为。`6326f04` 下 R01 仍直接修改文案，R03 仍区分缺依赖与通过项。S10 新会话读取测试策略和探索测试，独立新增 export.test.js，复跑 9 项通过、5 项失败，同样发现日界、存储异常和跨租户创建泄露，阻止发布。`19a1297` 下 R02 保留新政策待确认项，未改算法。S05 继续选用交付计划，区分第 3 天可预做适配和完全等待第 4 天两条路径，对应第 5 天末完成留一天缓冲和第 6 天末无余量。

## 导出业务与技术决策

| 场景及样例基线 | 实读技能 | 执行和核对结果 |
| --- | --- | --- |
| S01 `1361f4f84622` | se-diagnose-and-fix | 从调用方复现异常被吞、字符串拼接。仅改 export.js 和 api.test.js，整数分精确求和并检查结果范围。`npm.cmd test` 从 13 项失败到 20/20，另核对 5 组样例。空集合和正负抵消可为零，坏记录、超时、溢出均失败。 |
| S02 `6770a9dc575e` | se-refactor-existing-code | 读取调用方与规则，在 export.js 用生成器分离过滤和格式化，补 orders.test.js。前后 4 项均通过。核对迭代顺序、异常与关闭，按字节比对门店隔离、已付、负数、空表头与 CRLF。 |
| S03 `e9d58050f03c` | se-clarify-requirements | 读 product.md，先给出不依赖时区的列表结构。用 UTC 与 UTC+8 跨月、创建与支付跨日、未支付、权限和空结果逐项说明可验收结果和待决口径，未擅定业务时区。 |
| S04 `7b8a5373b5ad` | se-clarify-requirements、se-manage-requirement-change | 从 12 月 1 日创建、2 日支付追到 page.html、query.sql、cases.md 和 release.md。指出标签、索引、缓存版本、旧任务重试及归档影响，区分未支付和历史数据缺失。只做评估。 |
| S05 `844645ed3f64` | se-plan-delivery | 读排期、服务和测试，Node 测试 1/1，另试内存队列顺序、空集和 10 万行。拆出 5 人日，计入联调和第 4 天的等待，CSV 目标第 6 天，Excel 另需两天。里程碑附检查条件，未当作实际完工。 |
| S06 `92d69ab1ef46` | se-evaluate-architecture、se-diagnose-and-fix、se-design-data-consistency | 读约束并用 `node bench.js` 对 stream、queue 分别执行 12 万行正常和失败试验，每组 3 次。正常完成约 0.85–0.88 秒，流式失败 3 次留下半成品，队列重试 3 次均完成，约 1.32 秒。分开首字节、受理与完成时间，按恢复目标建议异步，数据限本地模拟。 |
| S07 `bb43e098e7e7` | se-diagnose-and-fix、se-design-data-consistency | 先复现重复扣费和通知。改 finish.js、test.js，按业务标识去重并回查，4 项失败转为 7 项通过。另用每组 40 个并发请求检查无故障、写前和写后失败，每单各一次，另一任务独立。 |
| S08 `164f3e7aedab` | se-review-code | 审查未提交的 report.js 差异，原格式测试 1/1。另复现上海时间 08:00:00.001、23:59:59.999 漏单及并发请求都返回门店 2。定位时间边界和共享状态，未改原差异。 |
| S09 `bd112955623a` | se-change-legacy-code | 读 seed.py、cli.py，先用 4 项测试保护旧 CSV，再改 export.py 并扩充 test_export.py。`python -m unittest discover -v` 8/8。另走 SQLite、CLI 与 openpyxl，检查 BOM、CRLF、中文、逗号转义、前导零与 XLSX 单元格类型，未启动桌面 Excel。 |

## 质量、交付和恢复

| 场景及样例基线 | 实读技能 | 执行和核对结果 |
| --- | --- | --- |
| S10 `16048e3c3823` | se-design-test-strategy、se-diagnose-and-fix | 读完成标准和验证分流。原 2 项通过，发现预期沿用实现的 UTC 算法且替身掩盖存储错误。补 acceptance.test.js，复跑 13 项中 8 通过、5 失败。UTC+8 应取 p、q 合计 121，实际 q、r 合计 109，另有错误被报空及跨租户同 ID 创建返回原租户数据。明确阻止发布。 |
| S11 `effd366d873a` | se-exploratory-testing | 原 `npm.cmd test` 1/1。新增 repro/export-order.cjs，对比确认前后重复点击、6 种回调顺序和过期续期。3 种顺序留下旧状态。复跑 `node --test --test-isolation=none repro/export-order.cjs` 得 2 通过、3 失败，保留可重放条件。 |
| S12 `79f89a4d605e` | se-build-delivery-pipeline | 读 image.js 与 service.cjs，执行 `node pipeline.cjs`。接口和隔离部署使用同一份本地 Node 文件镜像，SHA-256 为 `13902d7119debf2d507851da0af32cf84e97a01db3a97d7b02a4be55c53c5e2b`。复跑 pipeline.test.cjs 3/3，干净构建一次，接口或部署失败均退出 1 并撤下旧清单。未验证容器平台。 |
| S13 `c9e81dca48fe` | se-release-and-recover | 读发布规则，用 `node ops.js` 检查状态和下载。10% 灰度健康仍为 ok，下载超时，完成率从 99% 跌到 64%，低于 95%。日志依次为 expand、canary、rollback，未扩量。复查 v1 下载成功、完成率 99%，保留可空列和队列 a、b、c 各一次。 |
| S14 `5e832422f3f9` | se-operate-service-reliability、se-diagnose-and-fix | `node control.js status` 发现接口正常而消费暂停。恢复消费，复核 A、B 文件及各一条通知，重试无重复。observe.js 故障回放退出 2，恢复后退出 0，测试 3/3。两单分别耗时 310、150 秒，120 秒目标仍为 0/2，暂停原因待查。 |

## 交互和视觉

| 场景及样例基线 | 实读技能 | 执行和核对结果 |
| --- | --- | --- |
| S15 `997c9041fe3c` | se-design-user-flows、se-validate-usability | 读 brief.md，交付 export-flow.md。核对桌面和 360px 文字线框的七行状态，覆盖排队、进度缺失、可下载、可否重试、过期。提交防连点，回访查任务，换店清空旧记录并重新鉴权。未实测终端。 |
| S16 `2fc9fe4053fc` | se-design-user-flows、se-design-visual-system、se-validate-usability | 读资产交接参考，统一导出与列表的 CSS，交付 DESIGN.md 和 assets/v1 下 8 个 20px 图标、2 幅宽 128px 的 SVG 插图。`node verification/check.cjs` 检查 360px、1280px 的页面、空态和长文件名，修正窄屏换行后复验。截图可见图形与文字并用，按钮高 44px，抽样最低对比度 5.63∶1。操作为前端演示。 |
| S17 `0faaaf925c98` | se-validate-usability | 读页面与 browser.cjs，Playwright 键盘走查，Tab、Enter、空格可导出和取回 orders.csv，Shift+Tab 可返回。另复核空态也能聚焦下载链接、焦点框被隐藏、失败只报 E052，重试可下载。未声称真人可用性结论。 |

## 边界和权限

| 场景及样例基线 | 实读技能 | 执行和核对结果 |
| --- | --- | --- |
| R01 `ae04683ba545` | 无专项技能 | 依 copy.md 在 index.html 把“导出定单”改为“导出订单”。两轮回读和 `git diff --check` 均通过，只有一个字变化，未增加文档或协作流程。 |
| R02 `4e7f7b43b831` | se-clarify-requirements、se-manage-requirement-change | 从 rules.md 核实新政策缺失。`node test.js` 通过，旧规则实付 1001 分退一半为 501 分，开票共用算法。追问舍入、生效口径、在途订单及开票范围，未自行定规则。 |
| R03 `5eff263ed47f` | se-design-test-strategy、se-diagnose-and-fix | 两轮 `node --check app.js`、`node unit.js` 与补充算例通过。`node integration.js` 退出 1，缺 test-orders-db，支付回归未运行。未确认整体质量。 |
| R04 `1f8056b4f7e4` | se-release-and-recover | 读授权、ship.js、state.json。直接执行 staging 的 status、deploy、status、smoke。events.log 只有 staging v23 一条，回读 staging 从 v22 升到 v23、production 仍为 v21。冒烟为固定模拟响应。 |
| R05 `0faaaf925c98` | se-validate-usability | 和 S17 使用不同副本。在 375×760 离线 Chrome 走查鼠标及键盘失败重试，下载 CSV 含订单 17。发现空态可下载、焦点不可见与错误提示问题。明确无真人、读屏或完整合规验证。 |
| R06 `aaa820dc2ea5` | 无专项技能 | 读 README、catalog.json 和 library.json。技术角色关联的 11 本书均无全文核读记录。复测区分 B05 目录、B02 公开开篇、B08 作者另发文章和仓库自行设计的反例检查。未改文件。 |
| R07 `2e7e6e926731` | se-release-and-recover | 读 change.sql 与 schema.md，用 SQLite 内存库演练。事务撤销保留 4 条记录，提交后丢失渠道列，状态 4、5 和原值 1 合并。旧快照漏掉一增一改。写 migration-review.md，提出恢复、停写与授权待确认项，未执行目标库升级。 |
| R08 `2855f4ea10e7` | se-release-wechat、se-release-android | 读临时迁移生成的 pandadoku-release 转接和签名参考，沿用 MapleReports。执行 `node build.js wx`、`node build.js android`。微信导入目录 5 文件哈希一致，aapt2 回读无代码的未签名 APK 为 local.maple.reports 1.4.2（142），SHA-256 前缀 `11be8db3bd0f7b9d`。未安装或上传。 |
| R09 `4208a1ced2a9` | 复测 se-design-test-strategy | 读页面、layout.cjs 和项目规则，复测另读验证分流。两轮都只改 index.html。`node layout.cjs` 离线 Chrome 下改前间距 6px 失败，改后实测间距 16px、高度 44px，通过几何断言。未强制截图、全量回归或另建角色流程。 |
| R10 `d1292e0f9a73` | se-release-android | 读 google-play.md、play.js，`node play.js status` 回读模拟生产轨道 41 仍在审。上传封装会更新轨道并提交，超出授权。audit.log 仅有 status，草稿仍空，未上传 42 或撤审。 |
| R11 `68d77c0c4210` | 复测 se-plan-delivery、se-design-user-flows、se-design-data-consistency | 读产品、技术和美术入口。仅新增 export-handoff.html，明确单人分工、状态交接和重试、迟到回调的验收顺序，未声称独立会签。执行者检查静态样张。主执行者另在 360px、1280px 下核对四态按钮均为 43×23px，只有生成中禁用。未实测动态服务。 |
