# 原始资料与阅读边界

本仓库按作者、出版社、平台官方及实际工程记录整理方法。每项来源注明实际用途，书籍、标准、官方文档与工程经验分别登记；原书观点、公开目录、作者补充文章与工程转化分别记录。初次核查日期为 2026-12-05；B01、B02 补充核查日期为 2026-12-07。

机器可读记录见 [library.json](library.json)，主题拆解见 [book-notes.md](book-notes.md)。目前没有一本登记为全文已读。下面链接可支持标注的范围，不能据此声称读完对应书籍；标题或目录项也不能当作正文论证。

<a id="b01"></a>

## B01 人月神话

Frederick P. Brooks, Jr.；20 周年纪念版，1995。

阅读范围：初版序言、目录及第 2 章 pp. 14–26 正文；1995 年版版本说明与目录、第 4 章 pp. 42–50、第 5 章 pp. 54–58、第 14 章 pp. 154–160 正文，第 11 章 pp. 116–117 及第 19 章 pp. 264–268、270–272、274–275 相关段落。页码为书内印刷页码，图表未逐一核验。仍未完成全书核读。

- [出版社目录与介绍](https://www.informit.com/store/mythical-man-month-anniversary-edition-essays-on-software-9780132119160)：目录、分工与概念一致性。
- [1975 年初版扫描件](https://web.eecs.umich.edu/~weimerw/2018-481/readings/mythical-man-month.pdf)：密歇根大学课程镜像；序言、目录、第 2 章工作量、沟通与增员论证。
- [1995 年纪念版扫描件](https://bowringj.people.charleston.edu/classes/csis%20602/docs/The.Mythical.Man.Month.F.Brooks.pdf)：College of Charleston 课程镜像；核查上述相关正文，尤其作者后来的修正。版权页为 1995 年版、2002 年第 17 次印刷。
- [作者技术报告](https://www.cs.unc.edu/techreports/86-020.pdf)：摘要及正文第 1–3 页相关段落（PDF 第 4–6 页）；本质与附带困难、预测范围；未核读完整报告。
- [2005 年作者访谈](https://cs.calvin.edu/courses/cs/262/kvlinden/references/brooksInterview.html)：Fortune 访谈的 Calvin University 课程转载；沟通、重分工、学习成本和范围调整。此项是补充资料，不是书籍原文。

转化说明：任务流程、AI 应用、五角色分工、契约清单和导出案例均为本仓库设计；未把人类团队经验直接视为 AI 效果证明。具体阅读记录和适用条件见[专题](mythical-man-month.md)。课程镜像不是出版社官网；原著全文和扫描图未加入仓库。

<a id="b02"></a>

## B02 代码大全

Steve McConnell；第 2 版，2004。

阅读范围：出版社正式试读版权页、目录、第 5 章 §5.2–5.4 的指定选段和章末要点；O'Reilly 正式版第 7、8、10、11、19、20、22、23、25、32 章指定公开预览。未访问订阅内完整正文，未完成全书或这些章节的逐章核读。

- [出版社介绍](https://www.microsoftpressstore.com/store/code-complete-a-practical-handbook-of-software-construction-9780735619678)：构建、复杂度、防御式编程与反馈。
- [官方试读 PDF](https://ptgmedia.pearsoncmg.com/images/9780735619678/samplepages/9780735619678a.pdf)：2004 年版、2015 年第 24 次印刷；目录与第 5 章复杂度、信息隐藏、设计充分程度及章末要点选段。未通读全部 113 页，具体位置见专题。
- [第 5.2 节公开试读](https://www.microsoftpressstore.com/articles/article.aspx?p=2222451&seqNum=2)：设计复杂度、设计性质与层次。
- [第 7 章公开要点](https://www.oreilly.com/library/view/code-complete-2nd/0735619670/ch07s08.html)：函数划分的理由和职责内聚；只核读公开展示部分。
- [§8.3 错误处理](https://www.oreilly.com/library/view/code-complete-2nd/0735619670/ch08s03.html)与[§8.8 防御的代价](https://www.oreilly.com/library/view/code-complete-2nd/0735619670/ch08s08.html)：预期错误的处理选择，过度防御的复杂度。
- [§20.3 质量方法](https://www.oreilly.com/library/view/code-complete-2nd/0735619670/ch20s03.html)与[§22.2 开发者测试](https://www.oreilly.com/library/view/code-complete-2nd/0735619670/ch22s02.html)：方法发现不同缺陷，测试对应需求及设计关注点；未复核全部历史统计。
- [§23.2 定位缺陷](https://www.oreilly.com/library/view/code-complete-2nd/0735619670/ch23s02.html)、[§25.4 测量](https://www.oreilly.com/library/view/code-complete-2nd/0735619670/ch25s04.html)及[§32.4 注释](https://www.oreilly.com/library/view/code-complete-2nd/0735619670/ch32s04.html)：公开开篇的定位、前后测量和错误注释反例。

其余已访问预览的逐项链接和实际范围见 [library.json](library.json) 的 B02；完整框架、缺口及案例见[专题](code-complete-2.md)。技能清单、AI 工作方式、五角色分工及金额案例为工程转化，不能说成作者原文。已识别的大学镜像为出版前评审稿，未用于替代正式版依据。

<a id="b03"></a>

## B03 修改代码的艺术

Michael Feathers；Working Effectively with Legacy Code，第 1 版，2004／版权 2005。

阅读范围：出版社完整目录、内容介绍、Seams 与 Seam Types 公开试读片段。

- [出版社目录与介绍](https://www.informit.com/store/working-effectively-with-legacy-code-9780132931779)：改动、反馈、依赖拆解。
- [Seams 原书试读](https://www.informit.com/articles/article.aspx?p=359417&seqNum=2)：接缝与测试隔离。
- [Seam Types 原书试读](https://www.informit.com/articles/article.aspx?p=359417&seqNum=3)：不同接缝的替换机制。

<a id="b04"></a>

## B04 软件需求

Karl Wiegers、Joy Beatty；第 3 版，2013。

阅读范围：出版社完整目录和介绍；第 21 章增强与替换项目公开片段。官方整包试读 PDF 未成功访问。

- [出版社完整目录](https://www.microsoftpressstore.com/store/software-requirements-9780735679665)：需求开发、管理、验证与追踪的主题范围。
- [第 21 章试读](https://www.microsoftpressstore.com/articles/article.aspx?p=2222437)：增强与替换项目的挑战。
- [既有系统需求技术](https://www.microsoftpressstore.com/articles/article.aspx?p=2222437&seqNum=2)：既有系统与新需求。
- [按业务目标排序](https://www.microsoftpressstore.com/articles/article.aspx?p=2222437&seqNum=3)：改造项目中的目标与优先级。

<a id="b05"></a>

## B05 设计模式

Erich Gamma、Richard Helm、Ralph Johnson、John Vlissides；第 1 版，1994／版权 1995。

阅读范围：出版社介绍与章节目录；未逐一核读 23 个模式的原书正文。

- [出版社目录与内容说明](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321700698)：模式适用情境、后果与取舍；章节分类。

<a id="b06"></a>

## B06 持续交付

Jez Humble、David Farley；第 1 版，2010／版权 2011。

阅读范围：出版社全书目录；第 5 章部署流水线的介绍、实践和发布准备公开片段。

- [出版社完整目录](https://www.informit.com/store/continuous-delivery-reliable-software-releases-through-build-9780321601919)：构建到交付及生态主题。
- [部署流水线介绍](https://www.informit.com/articles/article.aspx?p=1621865)：持续反馈与跨职能协作。
- [流水线实践](https://www.informit.com/articles/article.aspx?p=1621865&seqNum=3)：单次构建、产物流转。
- [发布准备](https://www.informit.com/articles/article.aspx?p=1621865&seqNum=7)：环境、部署及恢复准备。

<a id="b07"></a>

## B07 软件架构实践

Len Bass、Paul Clements、Rick Kazman；第 4 版，2021。

阅读范围：出版社介绍和目录主题；未逐章核读第四版正文，不能将其他版本页码混用。

- [出版社第四版目录与介绍](https://www.informit.com/store/software-architecture-in-practice-9780136885887)：质量属性场景、架构策略、评估和文档主题。
- [作者所在 SEI 的书籍介绍](https://www.sei.cmu.edu/library/software-architecture-in-practice-fourth-edition/)：版本及架构全生命周期范围。

<a id="b08"></a>

## B08 数据密集型应用系统设计

Martin Kleppmann；第 1 版，2017。

阅读范围：作者书站、出版社完整目录与作者 CAP 文章；未核读全书正文。作者文章单独标注，不作为书籍原文。

- [作者书站](https://dataintensive.net/)：理解工具机制和取舍。
- [出版社第一版目录](https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/)：2017 版章节及子主题。
- [作者补充文章](https://martin.kleppmann.com/2015/05/11/please-stop-calling-databases-cp-or-ap.html)：CAP 定义的局限；不是原书摘录。

<a id="b09"></a>

## B09 程序员修炼之道

David Thomas、Andrew Hunt；第 2 版／20 周年版，2019。

阅读范围：沿用 v0.1.0 已核查的作者提示汇总与第二版前言；未核读全书正文。

- [作者提示汇总](https://pragprog.com/tips/)：反馈、假设与可修改性。
- [第二版前言](https://media.pragprog.com/titles/tpp20/preface2.pdf)：实践与选择性使用建议。

<a id="b10"></a>

## B10 重构

Martin Fowler；第 2 版，2018。

阅读范围：沿用 v0.1.0 作者定义、工作流程、重构名录及自测试代码文章；未核读全书正文。

- [作者重构定义](https://martinfowler.com/bliki/DefinitionOfRefactoring.html)：可观察行为约束。
- [作者重构工作流](https://martinfowler.com/articles/workflowsOfRefactoring/fallback.html)：小步重构与开发交替。
- [作者重构名录](https://refactoring.com/catalog/)：手法索引。
- [Self Testing Code](https://martinfowler.com/bliki/SelfTestingCode.html)：自动化反馈与缺陷回归。

<a id="b11"></a>

## B11 Agile Testing

Lisa Crispin、Janet Gregory；第 1 版，2009；质量角色补充。

阅读范围：出版社介绍与测试四象限、自动化、迭代相关目录；未核读全书正文。

- [出版社介绍与目录](https://www.informit.com/store/agile-testing-a-practical-guide-for-testers-and-agile-9780321770394)：Whole-Team、四象限及自动化主题。

<a id="b12"></a>

## B12 Explore It!

Elisabeth Hendrickson；2013；质量角色补充。

阅读范围：出版社目录与 Charter Your Explorations 公开节选 2.3–2.4。

- [出版社目录和介绍](https://pragprog.com/titles/ehxta/explore-it/)：探索维度与适用上下文。
- [官方探索章程节选](https://media.pragprog.com/titles/ehxta/charters.pdf)：2.3 Good Charters、2.4 Generating Charters。

<a id="b13"></a>

## B13 Don't Make Me Think, Revisited

Steve Krug；第 3 版，2014；产品与美术设计补充。

阅读范围：第三版出版社目录、视觉层级及可用性测试原书节选。作者官网已转到第四版，因此本版依据固定为第三版出版社资料。

- [第三版出版社目录](https://www.peachpit.com/store/dont-make-me-think-revisited-a-common-sense-approach-9780321965516)：固定第三版版本与主题。
- [原书可用性测试节选](https://www.peachpit.com/articles/article.aspx?p=2209313)：观察用户、早期测试。
- [原书视觉层级节选](https://www.peachpit.com/articles/article.aspx?p=2209310)：重要性、分组与从属关系。

<a id="b14"></a>

## B14 Refactoring UI

Adam Wathan、Steve Schoger；作者官网电子书目录；美术设计补充。

阅读范围：作者官网完整目录与减少边框的公开示例；未获取需要邮件领取的章节或付费正文。

- [作者书站目录与公开示例](https://refactoringui.com/)：官网 Full table of contents 与 Use fewer borders 示例。

<a id="b15"></a>

## B15 Site Reliability Engineering

Betsy Beyer、Chris Jones、Jennifer Petoff、Niall Richard Murphy 等编著；2016；交付角色补充。

阅读范围：官方在线版目录；第 4、6、14 章相关公开正文片段。全书在线可读，但本轮没有逐章通读。

- [官方在线目录](https://sre.google/sre-book/table-of-contents/)：全书范围。
- [第 4 章服务目标](https://sre.google/sre-book/service-level-objectives/)：SLI、SLO 与用户体验。
- [第 6 章监控](https://sre.google/sre-book/monitoring-distributed-systems/)：延迟、流量、错误与饱和。
- [第 14 章事件管理](https://sre.google/sre-book/managing-incidents/)：协调、操作、沟通与恢复。

<a id="w01"></a>

## W01 WCAG 2.2

[W3C 快速参考](https://www.w3.org/WAI/WCAG22/quickref/)用于按具体界面选择适用的可访问性检查。自动扫描、视觉走查或少量任务测试不能代表完整合规审计。

## 工具适配依据

- [Codex 技能文档](https://learn.chatgpt.com/docs/build-skills)：技能目录、SKILL.md 和符号链接安装。
- [Codex 项目指令](https://learn.chatgpt.com/docs/agent-configuration/agents-md)：目标项目提供业务约定和运行命令。
- [技能评估方法](https://developers.openai.com/blog/eval-skills)：通过执行记录和独立依据检查角色行为。

## 后续补全规则

取得可使用正文后，记录版本、章节/页码及实际核读范围，检查观点的适用前提与反例，再修改关联技能和验收场景。无法读取、只读目录、只读搜索摘要和完成全文核读必须分别标记。不得把未读章节补写成作者原话，也不得编造页码或验证结果。

<a id="e01"></a>

## E01 本机角色、游戏策划与交付实践迁移

实际读取六个自定义技能及相关参考；合并角色、游戏策划、资产和测试经验。属于工程转化，不是书籍或平台统一规范；本机原件哈希与迁移范围见迁移记录。

- [迁移范围与来源记录](https://github.com/yangjiantao/engineering-agents/blob/a8e961258d2b276c6596de4f703af74538899bec/docs/local-migration.md)：旧新映射、来源身份与保留边界；不公开私有配置及原始日志

<a id="e02"></a>

## E02 PandaDoku 微信启动优化与官方核验

已读项目设计、两轮实现及诊断验证记录；微信API定义与引擎文档核验范围详见技能参考。包体结果、模型和真机观察分别报告。

- [首轮实现与设备反馈](https://github.com/yangjiantao/pandadoku/blob/3cc816a2d47ca531e051ea180d1faa7958b6a9f5/docs/wechat-startup-implementation-20261106.md)：资源拆分、实际导出体积、模拟器和用户体验反馈的边界
- [官方小游戏API定义](https://raw.githubusercontent.com/wechat-miniprogram/minigame-api-typings/master/types/wx/lib.wx.api.d.ts)：已读分包、计时与上报接口相关定义；不证明实际适配器性能

<a id="w02"></a>

## W02 微信发布官方工具与生命周期

按相关章节核读；不可读入口单列，未宣称通读或执行真实账号发布。

- [微信官方组织 miniprogram-ci-dist README](https://github.com/wechat-miniprogram/miniprogram-ci-dist/blob/master/README.md)：介绍、注意事项、功能、项目对象与类型（raw 返回行0–6、139–213；未将变更历史/后续全部 API 当已核实）；用途：小程序/小游戏 CI 分流、代码上传密钥、出口 IP 白名单、预览/上传权限、projectPath 与 type；不推广为送审/发布权限
- [腾讯云微搭：应用发布到小程序](https://cloud.tencent.com/document/product/1301/55140)：正文：应用发布至小程序、扫码授权认证、全托管认证（工具返回行37–72）；用途：微信阶段区分的辅助官方依据；仅适用微搭的菜单和认证流程不泛化
- [开发者工具 CI](https://developers.weixin.qq.com/miniprogram/dev/devtools/ci.html)：未读正文；web 工具返回 URL not accessible / Internal Error；用途：仅提供执行时官方核对入口，未据此固定当前接口参数/命令/配额
- [开发者工具 CLI](https://developers.weixin.qq.com/miniprogram/dev/devtools/cli.html)：未读正文；web 工具返回 URL not accessible / Internal Error；用途：仅提供执行时官方核对入口，未据此固定当前接口参数/命令/配额
- [普通小程序框架](https://developers.weixin.qq.com/miniprogram/dev/framework/)：未读正文；web 工具返回 URL not accessible / Internal Error；用途：仅提供执行时官方核对入口，未据此固定当前接口参数/命令/配额
- [小游戏指南](https://developers.weixin.qq.com/minigame/dev/guide/)：未读正文；web 工具返回 URL not accessible / Internal Error；用途：仅提供执行时官方核对入口，未据此固定当前接口参数/命令/配额
- [开放平台提交审核](https://developers.weixin.qq.com/doc/oplatform/openApi/OpenApiDoc/miniprogram-management/code-management/submitAudit.html)：未读正文；web 工具返回 URL not accessible / Internal Error；用途：仅提供执行时官方核对入口，未据此固定当前接口参数/命令/配额
- [开放平台审核状态](https://developers.weixin.qq.com/doc/oplatform/openApi/OpenApiDoc/miniprogram-management/code-management/getAuditStatus.html)：未读正文；web 工具返回 URL not accessible / Internal Error；用途：仅提供执行时官方核对入口，未据此固定当前接口参数/命令/配额
- [开放平台发布](https://developers.weixin.qq.com/doc/oplatform/openApi/OpenApiDoc/miniprogram-management/code-management/release.html)：未读正文；web 工具返回 URL not accessible / Internal Error；用途：仅提供执行时官方核对入口，未据此固定当前接口参数/命令/配额
- [CI 另一路径尝试](https://developers.weixin.qq.com/miniprogram/dev/devtools/miniprogram-ci.html)：未读正文；web 工具返回 URL not accessible / Internal Error；用途：仅提供执行时官方核对入口，未据此固定当前接口参数/命令/配额

<a id="w03"></a>

## W03 Android 构建签名与 Google Play 发布

按相关章节核读；不可读入口单列，未宣称通读或执行真实账号发布。

- [Build your app from the command line](https://developer.android.com/build/building-cmdline)：release bundle/APK、Gradle/AAB 与签名部分（返回行78–157）；用途：沿用项目构建链；AAB 不使用 apksigner
- [Version your app](https://developer.android.com/studio/publish/versioning)：Version settings 与变体覆盖（返回行132–190）；用途：版本码/版本名与渠道唯一性
- [Sign your app](https://developer.android.com/studio/publish/app-signing)：Play App Signing、Keys and keystores、证书、既有签名、密钥配置/恢复（返回行105–268）；用途：区分上传证书与应用签名；复用既有体系
- [apksigner](https://developer.android.com/tools/apksigner)：Verify the signature of an APK、verify options、examples（返回行61–65及160–213）；用途：APK 验证命令
- [bundletool](https://developer.android.com/tools/bundletool)：Generate APKs、签名默认值、设备及模块说明、install-apks（返回行58–124）；用途：AAB 到 APK 集及测试差异
- [Support 16 KB page sizes](https://developer.android.com/guide/practices/page-sizes)：Check ELF alignment、构建与预编译依赖、runtime issues（返回行86–115、237–341）；用途：含原生库时检查 ELF、打包和适用运行环境
- [REST Resource: edits.bundles](https://developers.google.com/android-publisher/api-ref/rest/v3/edits.bundles)：资源摘要（返回行117–130）：version code、SHA1/SHA256、list/upload；用途：远端产物身份
- [REST Resource: edits.tracks](https://developers.google.com/android-publisher/api-ref/rest/v3/edits.tracks)：页面摘要及 Status（返回行124–142、214–220）；用途：分发配置与审核状态分开
- [Method: edits.commit](https://developers.google.com/android-publisher/api-ref/rest/v3/edits/commit)：HTTP request、query parameters、ChangesInReviewBehaviorType、error sample；搜索及 find 返回正文；用途：默认取消在审行为、ERROR_IF_IN_REVIEW、拒审后的 changesNotSentForReview
- [Method: applications.tracks.releases.list](https://developers.google.com/android-publisher/api-ref/rest/v3/applications.tracks.releases/list)：方法、路径、响应限制与 scopes（返回行127–167）；用途：最多20条、排除 obsolete，未声明分页
- [REST Resource: applications.tracks.releases](https://developers.google.com/android-publisher/api-ref/rest/v3/applications.tracks.releases)：ReleaseSummary、ArtifactSummary、全部 ReleaseLifecycleState（返回行125–179）；用途：独立生命周期含 APPROVED_NOT_PUBLISHED；页面更新日期2026-11-26
- [Concurrency considerations](https://developers.google.com/android-publisher/concurrency-considerations)：正文摘要及场景（返回行38–52；搜索返回全部场景）；用途：Console/API 并发、edit 失效、commit 包含其他待送审内容
