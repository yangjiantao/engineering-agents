# 官方来源与核验边界

核验日期：2026-12-05。以微信小游戏文档、微信官方组织的 API 定义和对应引擎手册为依据。以下访问状态只代表本轮；使用技能时重新核对与任务有关的版本和页面。未摘抄官方长文，不保存第三方教程作为平台规则。

## 微信平台

| 来源 | 本轮读取状态 | 可用于什么 |
| --- | --- | --- |
| [微信小游戏官方 API 类型仓库](https://github.com/wechat-miniprogram/minigame-api-typings) | README 已读，声明 API 定义随文档生成 | 确认小游戏 API 来源；不拿小程序类型包替代 |
| [官方 `lib.wx.api.d.ts`](https://raw.githubusercontent.com/wechat-miniprogram/minigame-api-typings/master/types/wx/lib.wx.api.d.ts) | 已读相关接口与注释 | `loadSubpackage` 及进度字段、`preDownloadSubpackage`、`getPerformance/Performance.now`、`reportPerformance`、`reportScene` 的签名与约束 |
| [分包加载](https://developers.weixin.qq.com/minigame/dev/guide/base-ability/subPackage/useSubPackage.html) | 从官方 API 和 Cocos 文档交叉取得链接，正文未能读取 | 平台主包/分包/总包配额、依赖和规则的当次核验入口 |
| [wx.loadSubpackage](https://developers.weixin.qq.com/minigame/dev/api/base/subpackage/wx.loadSubpackage.html) | 页面不可读；官方类型定义可读 | 以类型定义佐证调用语义，真机验证适配器；不声称已读网页全文 |
| [wx.getPerformance](https://developers.weixin.qq.com/minigame/dev/api/base/performance/wx.getPerformance.html) / [Performance.now](https://developers.weixin.qq.com/minigame/dev/api/base/performance/Performance.now.html) | 前者网页不可读；相关类型及注释已读 | 时间单位和可用接口核验。定义将 `now()` 记为微秒；勿直接套用浏览器毫秒 |
| [wx.reportScene](https://developers.weixin.qq.com/minigame/dev/api/data-analysis/wx.reportScene.html) / [启动场景上报说明](https://developers.weixin.qq.com/minigame/dev/guide/performance/perf-action-start-reportScene.html) | 链接和相关 API 注释已读，页面正文本轮未核验 | 官方启动阶段场景上报入口；上线前核对场景、字段和后台配置 |
| [wx.reportPerformance](https://developers.weixin.qq.com/minigame/dev/api/base/performance/wx.reportPerformance.html) | 官方类型及“后台先配置”注释已读；页面正文未核验 | 项目具备对应指标配置时的可选上报，不默认已生效 |

由官方类型定义确认的接口要点：分包任务进度有 `progress`、已写字节 `totalBytesWritten` 和预期字节 `totalBytesExpectedToWrite`；普通分包预下载后仍有加载执行步骤。API 定义证明接口合同，不能证明当前微信/引擎适配器已经正确执行，更不能证明回调间隔、性能或线上数据必达。

不将微信小程序的页面路由、`setData`、`lazyCodeLoading` 等建议直接用于小游戏。独立分包、代码分包、Worker、iOS 模式和插件能力按具体小游戏类型、引擎、版本、账号权限及当前文档核验。不要从搜索摘要抄一个包体限制写成长期不变规则。

## 微信适配方案的历史资料与迁移

[微信小游戏适配文档旧仓库](https://gitee.com/wechat-minigame/minigame-transform) 首页本轮可读，明确声明已迁往 [微信开发者文档](https://developers.weixin.qq.com/minigame/dev/guide/game-engine/unity-webgl-transform.html)，旧文档停止更新；新入口本轮不可读。旧目录可帮助定位启动时序、首场景、资源按需加载与 WASM 分包等主题，不能作为当前兼容性承诺。

旧 GitHub 仓库入口本轮不可用，不将搜索中出现的个人 fork 冒充仍在维护的官方文档。不能读取当前官方页面时，记录访问限制，使用仍可核实的官方 API/引擎资料提出保守探针；涉及资格、配额和模式切换的操作等待实际核验。

## 引擎官方资料

| 来源 | 已核实内容 | 使用边界 |
| --- | --- | --- |
| [Godot 4.6：PCK/ZIP 与运行时挂载](https://docs.godotengine.org/en/4.6/tutorials/export/exporting_pcks.html) | 运行时资源包、挂载返回值、同路径覆盖及 `replace_files=false`、过早 preload 的影响 | 通用 Godot 能力；微信宿主 FS 桥接需额外探针 |
| [Godot 4.6：构建体积优化](https://docs.godotengine.org/en/4.6/engine_details/development/compiling/optimizing_for_size.html) | size/profile/模块/3D 等裁剪路径，动态用途可能被 feature detection 漏判 | 对照项目实际版本与构建锁；不能简单删中文 text server/ICU |
| [团结引擎：性能优化指引](https://docs.unity.cn/cn/tuanjiemanual/Manual/Optimization.html) | 下载数据、WASM 下载/编译、引擎/首场景三类成本；裁剪和首包依赖审计 | 页面显示 1.3；Unity/团结参数仅应用该路线 |
| [Cocos Creator 3.8：小游戏分包](https://docs.cocos.com/creator/3.8/manual/zh/editor/publish/subpackage.html) | Asset Bundle 到小游戏分包的配置与生成，分包与远程包区别 | 页面配额数字属引擎文档转述，仍去微信平台确认当前限制 |
| [Cocos Creator 3.8：加载与预加载](https://docs.cocos.com/creator/3.8/manual/zh/asset/preload-load.html) | 预加载只下载，解析初始化仍需加载；预加载完成不等于取得资源 | 按对应版本使用，不能把所有引擎 preload 都理解为相同语义 |
| [Cocos Creator 3.8：iOS 内存与性能](https://docs.cocos.com/creator/3.8/manual/zh/editor/publish/wechat-ios-optimize.html) | 已读取内存构成与优化方向 | 定位资源、音频、Canvas 等成本；模式资格与性能收益另核验 |

## 每次接手的最小复核

1. 识别锁定引擎/SDK/基础库版本，打开本轮确实要用的官方页面；记录链接、版本、核验日期和相关结论。
2. 将“官方明确说明”“项目源码观察”“工程推断”“当前实测”标开。引擎建议不自动升级为微信平台规则。
3. 包体配额、分包能力、平台特性或接口字段出现冲突时，优先当前平台文档与对应版本合同，并做最小真实导出/真机探针；未核实不填确定值。
4. 官方网页不可读时，已读官方类型能解决 API 合同问题；无法覆盖的资格/配额/规则保持待核验。不要把本轮访问失败写成平台永久不可用。

本技能的分阶段决策、抽样方案、证据分级和回退办法是结合 PandaDoku 复盘形成的工程方法；不是微信发布的统一性能标准，也不承诺固定提速比例。
