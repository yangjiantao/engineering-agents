# 构建、签名与候选对应

在准备 AAB/APK 或排查签名、安装问题时读取。下述工具只是适用时的选择，不替代项目封装与固定签名器。所有占位值先替换为本轮核实值；不要直接执行含占位符的命令。

## 选择构建入口

- 先读项目构建文档、依赖锁、CI 和任务脚本，核对所选框架、SDK/JDK、模块、flavor/buildType 与实际输出路径。原生 Gradle 项目可读取 wrapper 的任务列表确定真实任务，如相应的 `bundle<Variant>` 或 `assemble<Variant>`；其他框架用其既有封装，避免直接绕过资源导入、适配或版本注入。
- 构建输入固定至可说明的源码快照。按项目约定使用干净检出、归档或构建系统隔离；不强制项目必须采用某个主分支或 tag 名。已有发布源码标识只读核对，不移动来“修正”记录。
- 从最终包体读取应用标识、版本、最低/目标 SDK、ABI、权限与资源，核对生产配置、调试标志、真实/测试 SDK 设置及意外文件。当前商店的目标 API、包体、原生库和其他发布要求在执行时查官方来源，不能把历史数字当永久门槛。

## 签名与产物检查

- 复用项目已登记的密钥来源与证书。只记录公开证书摘要；密码、私钥和令牌不放入仓库、命令回显或日志。已有密钥缺失先排查和交接，不生成新密钥冒充升级身份。
- AAB 使用项目签名流程、Gradle 或适用的 JAR 签名工具；`apksigner` 不用于签 AAB。APK 用项目流程并以 `apksigner verify --verbose --print-certs <本次APK绝对路径>` 验证；签名后改包会破坏签名，须重新核验最终文件。AAB 的完整 JAR 签名与证书由项目验证器或适用 JDK 工具核验，结构检查不能替代签名检查。
- Google Play 的 upload key 用于验证上传者；app signing key 用于分发安装包。核对相应证书，不把本地上传证书当用户设备上的最终证书。跨渠道更新还要检查实际应用签名及升级兼容，不能仅因包名相同就认为能覆盖安装。
- 使用现有 `bundletool` 检查 AAB 并在需要时生成设备 APK 集；AAB 不能直接作为 APK 安装。生成 APK 时未显式提供签名信息可能使用 debug key，因此记录实际生成 APK 的证书和与 Play 分发的差异。按场景安装对应设备拆分包，单一 universal APK 不自动覆盖动态模块交付。
- 含原生库时按当前 Android 官方文档检查 ELF 与 APK 打包对齐、依赖 SDK 及适用的 16 KB 设备运行；只有压缩包对齐通过不能证明原生代码可运行。纯托管实现也需核查依赖是否带入原生库。
- 最后对签名后的交付产物计算 SHA-256、大小，记录源码、构建命令/版本、变体、包名/版本及证书。验收 APK 与最终 AAB 具有不同哈希是正常的，应记录生成关系与配置差异，不能声称字节相同。

## 验收安装与恢复

- 优先项目隔离的验收路径，保护现有数据。覆盖安装受应用签名、版本与安装来源约束，失败先确认根因；卸载不一定能解决 Play/服务端来源限制。
- 需要卸载或清数据时先依据当前授权评估和处理备份，记录无法保留的数据；旧项目的历史授权不适用于新项目。验收账号与生产账号、真实 SDK 与受控回调分别记录。
- 构建失败、签名不符、包体配置错误时保留本次报告和输入摘要；修复后重新产生并验证候选。不替换签名器、改保护条件或重用旧产物来制造成功记录。

## 官方来源

核实日期：2026-12-05；执行时更新与当前工具/渠道相关的要求。

- [命令行构建](https://developer.android.com/build/building-cmdline)：release 变体、Gradle/AAB、JAR 签名及 AAB 不使用 apksigner。
- [版本管理](https://developer.android.com/studio/publish/versioning)：versionCode/versionName、变体覆盖及已用码限制。
- [应用签名](https://developer.android.com/studio/publish/app-signing)：upload key 与 app signing key、证书与升级。
- [apksigner](https://developer.android.com/tools/apksigner)：APK 签名验证与公开证书信息。
- [bundletool](https://developer.android.com/tools/bundletool)：APK 集生成、默认 debug 签名、设备安装与模块限制。
- [16 KB 支持](https://developer.android.com/guide/practices/page-sizes)：原生库 ELF、打包及运行检查。具体版本/政策不在此固定。
