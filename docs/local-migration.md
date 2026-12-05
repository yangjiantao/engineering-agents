# 本机技能迁移与唯一维护源

2026-12-05，基线 `085c8e3`，候选版本 0.3.0。将已保存的三个角色与相关工程方法合入现有五角色，新增四项专项技能。所有迁移均以实际目录和内容指纹核对；本文不包含私人路径、凭据或原始日志。

## 旧新映射

| 旧入口 | 统一维护入口 | 处理 |
| --- | --- | --- |
| `product-lead` | `se-product-owner` | 角色合并，游戏策划另见 `se-design-gameplay-and-balance` |
| `technical-lead` | `se-technical-lead` | 技术实现和相关自测保留；测试与发布方法按五角色分工 |
| `art-designer` | `se-visual-designer` | 角色合并，游戏资产规格补入视觉技能 |
| `wechat-minigame-startup` | `se-wechat-minigame-startup` | 平台专项与项目复盘，保持证据边界 |
| `pandadoku-release` | `se-release-wechat`、`se-release-android` | 新微信技能与项目无关；旧入口原为双平台，转接时仍保留两个平台范围 |
| `pandadoku-aab-release` | `se-release-android` | Android 框架、包名、签名和渠道全部从目标项目读取 |

`se-` 正文是维护源；旧名仅为显式调用兼容壳，不会隐式激活，也不保存重复方法。新技能本身默认可被自动发现。系统和插件提供的技能不迁移、不复制。

共享方法留在本仓库；业务仓库继续保存其业务规则、包名、实际构建工具、平台配置和项目发布要求。PandaDoku 原有项目技能及专用检查脚本仍由其业务仓库保存，本次未将这些脚本复制成跨项目工具。个人习惯与长期授权仍取自用户级指令；旧技能中的历史授权不移植到其他项目。

公共协作、候选身份和能力/证据边界已从旧产品角色的私有目录移至本仓库 references。原来的角色名不表示真的启动了多个独立执行者。默认不截图、所有动画必须人工真机、固定 PR 顺序等个人或项目约定没有升级为通用硬规则。

## 一台机器的一处发现目录

现有安装器默认 `~/.agents/skills`，也支持 `--target-dir`。按实际宿主选择一个发现目录：本轮目标机器已从 `~/.codex/skills` 加载自定义技能，因此迁移在该目录进行，不再另装一套 `se-*` 链接。其他机器应核对其真实发现路径。

把共享仓库放在长期保留的位置。使用稳定分支/提交，避免把安装链接指向临时目录、即将归档的 worktree，或在进行中的任务里悄然更新文本。未合并候选须说明分支和提交；切换或回退前处理当前链接。

## 计划、应用与回退

以下路径为示例，请换成本机实际目录。这些命令只管理技能，不构建或发布应用。

```sh
python3 adapters/codex/install.py check
python3 adapters/codex/migrate.py plan --target-dir ~/.codex/skills --output /tmp/engineering-skills-plan.json
```

读取计划中的源版本、目标目录、原件指纹、新链接和旧名映射。计划只读技能目录，输出是本机私有记录，不提交仓库。维护源或旧技能在计划后发生变化，apply 会拒绝，须重新计划。

```sh
python3 adapters/codex/migrate.py apply --plan /tmp/engineering-skills-plan.json --backup-dir ~/.codex/skill-backups/engineering-agents-20261205
python3 adapters/codex/install.py status --target-dir ~/.codex/skills
```

apply 在私有备份目录保留原来的完整目录，通过链接安装共享条目，并生成必要的旧名兼容壳。已有同源链接保留；同名其他内容、旧技能中的符号链接和不支持类型都会阻止迁移，不跟随其读取私有文件。中途失败尝试恢复原目录和本次新增链接；备份清单保留实际状态。

```sh
python3 adapters/codex/migrate.py rollback --backup-dir ~/.codex/skill-backups/engineering-agents-20261205
```

回退先检查整个事务，拒绝覆盖安装后的用户修改；只移除本次新增且仍指向原维护源的链接，保留已有链接及无关技能。恢复不要求删除备份记录。迁移后再次生成计划应无变更。需要回退仓库版本或移动维护源时，先在原位置执行迁移 rollback，再使用现有 uninstall；否则可能遗留兼容壳或旧链接。

备份含旧项目操作参考，作为迁移原件保留，不能视为仍有效的发布授权；当前业务事实仍从目标业务仓库核对。迁移工具没有自动下载、覆盖配置、更新业务项目或后台同步功能。

## 来源与验证边界

- 输入为本机六个自定义技能及相关参考；迁移前的完整文件身份保存在私有计划与备份清单中。旧角色工程经验登记为 E01，微信启动复盘登记为 E02。
- 官方发布资料登记 W02/W03；微信部分开放文档不可读的事实保留在技能参考，不把官方 CI 上传能力推成审核/发布权限。
- 所有新角色和技能需要目录、来源、归属和场景引用一致；安装与迁移测试只在临时目录执行，不证明模型行为或手机性能。
- 模型试用的场景输入、实际输出范围和结论保存在 `evals/results/`。未运行的旧场景保持未运行，不能用新场景通过覆盖所有角色历史场景。
- 仅整理技能不触发 Android/微信构建、签名、上传、审核、发布或云端部署。
