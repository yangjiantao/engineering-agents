# 微信平台阶段、恢复与官方核实

仅在本轮涉及平台交互时读取。所有动作针对同一 AppID 和可核实候选；根据当前官方界面或实际已配置工具选择入口，不把表中概念当通用 API 参数。

| 阶段 | 执行前核对 | 成功证据与停止点 |
| --- | --- | --- |
| 本地预览 | 产物、配置、预览对象与身份 | 预览回执/入口关联本次候选；预览不证明开发版本已上传 |
| 上传开发版本 | 上传授权、正确项目/根目录、版本说明，原始交付包与验收包差异 | 保存官方上传回执，并在平台可用入口回读开发版本的版本号、时间和说明；CLI/CI 成功只先记上传成功，不声称体验版已切换 |
| 体验版 | 本轮允许设置体验版；已选开发版本与体验范围 | 回读体验版对应版本/说明与入口；仅在需要且有授权时调整体验成员，二维码可扫不代表验收通过 |
| 提交审核 | 送审授权、准确候选、平台要求的信息与可用审核路径，当前有无在审版本 | 保存审核记录/标识与提交时间，回读审核中状态；不因上传成功自动送审，不覆盖或撤回他人的在审版本 |
| 审核通过 | 查询对应审核记录，确认候选及驳回意见是否已解决 | 平台显示该版本通过；通过记录不代表已上线 |
| 发布 | 上线授权、已通过版本、项目验收门槛，明确全量/分阶段及后端依赖 | 回读线上版本、发布时间和分发范围；再用正式入口做必要冒烟。发布请求成功不能独自证明用户已获得新版本 |

“体验版”是可被指定的版本用途，不能默认所有上传候选都已成为体验版。是否必须经历体验版才能送审、体验版选择入口及成员限制，以当前账号能力和官方界面为准。小程序与小游戏应使用对应后台及官方文档，不把第三方平台代码管理接口当普通账号的通用权限。

## 工具与失败恢复

- 优先项目已有脚本并检查其真实副作用：有的命令会合并上传、配置和送审，不能用于较窄授权。CLI 参数以安装版本帮助及当前官方说明为准；CI 的上传权限不等于拥有提审/发布权限。不要复制 AppSecret、CI 私钥或令牌到仓库、日志和交付物。
- 使用 `miniprogram-ci` 时核对真实 `type`（普通小程序 `miniProgram`、小游戏 `miniGame`），`projectPath` 指向本次 `project.config.json` 所在目录；配置采用项目已验证方案，不能默认普通小程序类型用于小游戏。代码上传密钥与执行出口 IP 白名单须可用，缺失时交接管理员配置，不为了通过上传自动取消 IP 限制。上传密钥的预览/上传能力不能推定为送审或发布能力。
- 超时、断线或回执不明时，先读开发版本、体验版、在审记录或线上状态，按版本、时间及说明定位本次动作；确认未完成后再决定重试。不因状态传播延迟反复上传、提审或发布。
- 保存可恢复的候选摘要、上传/审核标识、最近已知状态与检查时间。已有在审版本、账号权限缺失、平台必填项无法自动完成时停在受影响动作，交付最短人工步骤。
- 回退、撤回审核、替换体验版、变更线上服务或恢复旧版本都可能影响现有用户；只执行已授权且平台当前支持的动作。先核对旧客户端/服务端兼容和实际可回退版本，不承诺平台一定允许恢复旧版本。

## 官方来源与已核实边界

核实日期：2026-12-05。只采用官方资料；执行时重新核对可能变化的参数、限制与账号能力。

- 已读取微信官方组织的 [miniprogram-ci README](https://github.com/wechat-miniprogram/miniprogram-ci-dist/blob/master/README.md) 的介绍、注意事项、功能和项目对象部分：支持小程序/小游戏，预览与上传使用代码上传密钥和 IP 白名单；`type` 与项目根目录须明确。这是 CI 的依据，不是审核/发布 API 手册。
- 已读取 [腾讯云微搭：应用发布到小程序](https://cloud.tencent.com/document/product/1301/55140) 的“应用发布至小程序”“扫码授权认证”“全托管认证”段落。它支持开发版、送审、审核通过、正式发布的阶段区分；它的微搭菜单、认证和等待时间不推广为所有微信项目的要求。
- [微信开发者工具 CLI](https://developers.weixin.qq.com/miniprogram/dev/devtools/cli.html)、[CI](https://developers.weixin.qq.com/miniprogram/dev/devtools/ci.html)、[小程序框架](https://developers.weixin.qq.com/miniprogram/dev/framework/)、[小游戏指南](https://developers.weixin.qq.com/minigame/dev/guide/)：本次 web 工具无法读取正文，未从这些页面核实当前命令、配额和小游戏发布细节；CI 的上述可读官方 README 可补充其自身范围的依据。执行时读取可访问官方文档与安装工具帮助；不能把本文件当已验证的命令手册。
- [开放平台提交审核](https://developers.weixin.qq.com/doc/oplatform/openApi/OpenApiDoc/miniprogram-management/code-management/submitAudit.html)、[审核状态](https://developers.weixin.qq.com/doc/oplatform/openApi/OpenApiDoc/miniprogram-management/code-management/getAuditStatus.html)、[发布](https://developers.weixin.qq.com/doc/oplatform/openApi/OpenApiDoc/miniprogram-management/code-management/release.html)：本次均不可读取正文。仅作为官方核对入口；未确认账号适用性及参数前不得调用。体验版当前接口/菜单也需在执行环境核实。
