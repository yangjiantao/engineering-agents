# Google Play 指定轨道发布与恢复

仅用于本轮明确涉及 Google Play 的操作。项目工具与用户指定的访问方式优先；这里不默认必须用浏览器或必须用 API。读取真实脚本能力和当前官方接口，不照搬其他项目的包名、轨道、密钥路径或历史授权。

## 写入前检查

- 核对包名、已配置账号权限、目标 track、产物 SHA-256/versionCode、说明与验收门槛。目标可能是内部、封闭、开放或生产轨道；用项目实际 track 标识，不能因脚本内默认值误发其他轨道。草稿、送审、发布及 rollout 比例明确到本轮授权。
- 回读当前发布生命周期、轨道和可用产物，核对准备送审的其他改动。API commit 可能一并提交 Console 中待送审的变化，因此“只改指定轨道”仍须确认应用级待审内容未越过授权。
- 复用现有未完成 edit 并核对其有效性和归属。创建新的同用户同应用 edit 可能使旧 edit 失效；Console 或其他编辑者的提交也可能使 edit 失效。避免并行写入。
- 只读预检工具若内部创建/删除临时 edit，也有事务副作用，应先读实现；不能因名为 verify 就假设纯 GET。

## 上传与送审

1. 按当前项目工具准备 edit、上传本次签名 AAB/APK，并核对远端 versionCode 与可用摘要。AAB 的 Bundle 资源提供 SHA-256，可与本地签名文件比对；其他产物读取对应官方资源，不能凭文件名推定成功。
2. 仅更新指定轨道及已授权发布字段。保留其余已需服务的版本及范围；不要把完整轨道列表替换为单一新版本而无视既有 rollout。按授权选择 draft 或其他分发配置，不把 `completed` 当审核结果。
3. commit 前核对 edit 的全部变化。当前 API 的 `changesInReviewBehavior` 默认会取消在审改动并重新提交；未经覆盖该行为的授权，显式使用 `ERROR_IF_IN_REVIEW`，保留已有审核。遇到在审阻塞先回读，不自动改为取消审核。
4. 仅“上传草稿”时，不调用包含送审副作用的封装。不把 `changesNotSentForReview` 当所有情况下都适用的通用草稿开关；当前官方说明限定其拒审后的行为。工具无法兑现期望终点时，先说明具体能力缺口。
5. 保存 editId、包名/track/versionCode、上传摘要、回执与时间；commit 成功后独立读取实际生命周期。账号需要 Console 才能完成的声明/法律同意等事项据实交接，不声称 API 已完成。

## 独立回读生命周期

当前官方只读端点：

```text
GET https://androidpublisher.googleapis.com/androidpublisher/v3/applications/{packageName}/tracks/{track}/releases
```

用 `activeArtifacts[].versionCode` 匹配本次候选，记录 `releaseName`、`track`、`releaseLifecycleState` 与检查时间。当前文档写明最多返回 20 个、排除 obsolete 的 release，未声明分页；不能把该列表当完整历史已用版本码清单。需要查唯一性时结合项目发布账本及适用产物接口，缺口明确保留。

| releaseLifecycleState 后缀 | 可报告事实 |
| --- | --- |
| `DRAFT` | 草稿，尚未就绪 |
| `NOT_SENT_FOR_REVIEW` | 待送审，仍需操作 |
| `IN_REVIEW` | 已送审，审核中 |
| `APPROVED_NOT_PUBLISHED` | 已审核通过，等待手动发布 |
| `NOT_APPROVED` | 审核未通过，保留平台原因 |
| `PUBLISHED` | 在该轨道对用户可用；还须结合 rollout/暂停状态描述实际范围 |
| `UNSPECIFIED` 或未知值 | 原样记录，不能推断通过 |

以上完整枚举前缀为 `RELEASE_LIFECYCLE_STATE_`。`PUBLISHED` 也可能包含部分 rollout 或可恢复的已暂停发布，不能直接写“全量上线”。`edits.tracks` 的 draft/inProgress/halted/completed 是分发配置状态；edit 中写入 completed、上传成功或 commit 成功均不足以单独证明审核通过。

## 失败与恢复

- 超时或连接断开后先按原 editId 查询 edit、产物和轨道，再按 versionCode 回读独立生命周期；状态不明时不重复上传或 commit。保留报告，确认远端已完成就复用该结果。
- edit 过期或失效时先检查当前已提交状态及其他编辑者变化，再决定是否新建；不盲目重放旧快照覆盖新配置。已有审核、权限或必填表单阻塞时停在受影响动作。
- 暂停 rollout、取消审核、提高分发比例、恢复旧版本或发送补丁都需要匹配本轮授权与渠道能力。已安装用户不因暂停自动降级；版本回退及服务端恢复单独判断，不能承诺已分发包会从设备撤销。

## 官方来源

核实日期：2026-12-05。以下已读正文与字段；实际调用时核对当前版本及权限。

- [Bundle 资源](https://developers.google.com/android-publisher/api-ref/rest/v3/edits.bundles)：版本码、SHA-256 与 list/upload。
- [轨道分发配置](https://developers.google.com/android-publisher/api-ref/rest/v3/edits.tracks)：状态及分发字段。
- [commit](https://developers.google.com/android-publisher/api-ref/rest/v3/edits/commit)：默认在审行为、ERROR_IF_IN_REVIEW、changesNotSentForReview。
- [发布列表](https://developers.google.com/android-publisher/api-ref/rest/v3/applications.tracks.releases/list) 与 [ReleaseSummary/生命周期](https://developers.google.com/android-publisher/api-ref/rest/v3/applications.tracks.releases)：独立只读查询与审核/发布区分。
- [并发注意事项](https://developers.google.com/android-publisher/concurrency-considerations)：edit 失效及 commit 包含其他待送审改动。
