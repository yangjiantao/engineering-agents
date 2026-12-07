# 版本与官方能力核验

只核对本任务用到的 API、配额、插件和引擎版本。完整来源与已读范围按 catalog 的 E02/W02 及 library.json 对应记录查询；历史核查不代表当前平台保证。

- 微信小游戏 API 使用[官方类型定义](https://raw.githubusercontent.com/wechat-miniprogram/minigame-api-typings/master/types/wx/lib.wx.api.d.ts)核对 loadSubpackage、进度、预下载、性能与上报接口；执行时确认基础库和适配器，不能用小程序类型替代。
- 主包、分包、总包、WASM 与 iOS 模式核对[小游戏指南](https://developers.weixin.qq.com/minigame/dev/guide/)当前规则。网页不可读时类型定义只支持接口语义，无法覆盖的资格、配额及兼容保持待核验。
- Godot、Cocos、Unity/团结分别核对所用版本的导出、资源管理、启动与适配文档。历史适配器或其他引擎案例不作为当前能力证明，未知方案先做最小真实导出探针。
- 需要历史失败线索时，按 E02 的固定提交查询原项目材料；只迁移问题机制和验证方法，不复制包体预算、三秒品牌停留、私有协议或项目授权。

工程抽样、优化分支与恢复方法不是微信统一准入标准，也不承诺固定提速比例。
