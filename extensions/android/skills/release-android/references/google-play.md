# Google Play 轨道与审核

仅在当前任务涉及 Play 时读取。核对实际工具、权限和 W03 中当前官方接口；不默认使用 API 或浏览器。

## 写入

1. 核对包名、track、候选 versionCode/哈希、说明、验收及目标状态/比例。回读现有发布和应用级待审改动；commit 可能提交 Console 的其他变化。
2. 核对已有 edit 的有效性与归属，避免并行写入；新 edit 或其他编辑者/Console 提交可能使旧 edit 失效。名为预检的脚本若创建 edit 也有副作用。
3. 上传本次签名包，AAB Bundle 的远端 SHA-256 与本地比对；只更新授权轨道与字段，保留已有版本及 rollout。
4. commit 前审查全部变化。当前接口默认可能取消在审改动后重提；未经该行为授权，使用 `changesInReviewBehavior=ERROR_IF_IN_REVIEW`，遇阻先回读。`changesNotSentForReview` 不作为通用草稿开关，按其拒审后适用条件核对。
5. 仅上传草稿不调用带送审副作用的封装。保存 editId、track、versionCode、摘要和回执；账号要求的表单或法律同意据实交接。

## 独立回读

```text
GET https://androidpublisher.googleapis.com/androidpublisher/v3/applications/{packageName}/tracks/{track}/releases
```

按 activeArtifacts[].versionCode 匹配本次候选，记录 releaseName、track、releaseLifecycleState 和时间。当前列表最多 20 条且排除 obsolete，不视为完整已用码历史；唯一性还需发布账本及适用产物接口。

| 生命周期后缀（前缀 RELEASE_LIFECYCLE_STATE_） | 可报告事实 |
| --- | --- |
| DRAFT / NOT_SENT_FOR_REVIEW | 草稿／待送审 |
| IN_REVIEW | 审核中 |
| APPROVED_NOT_PUBLISHED / NOT_APPROVED | 通过待发布／未通过 |
| PUBLISHED | 该轨道可用，结合 rollout 和暂停说明实际范围 |
| UNSPECIFIED 或未知 | 原样保留，不能推断通过 |

edits.tracks 的 draft/inProgress/halted/completed 是分发配置；写 completed、上传或 commit 成功不单独证明审核通过或全量上线。

## 恢复

超时先按 editId 查事务、产物和轨道，再按 versionCode 查生命周期；状态不明不重复写入。edit 失效时检查其他提交，不重放旧快照覆盖新配置。暂停、撤审、扩量和回退按授权与渠道能力执行；暂停不使已安装用户自动降级，客户端与服务端恢复分开判断。
