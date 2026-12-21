# 旧入口迁移与回退

仅在需要兼容旧名称时读取。映射由 adapters/codex/migrate.py 的 ALIASES 维护；本工具只迁移技能，不构建或发布业务应用。

用宿主实际发现目录替换示例路径。输出计划和备份放本机私有位置，不提交仓库。Windows 下使用 `python`，将 `/tmp` 换为本机临时目录，备份目录与技能目录放在同一卷的不同位置，便于原子移动。

```sh
python3 adapters/codex/migrate.py plan --target-dir ~/.codex/skills --output /tmp/engineering-skills-plan.json
python3 adapters/codex/migrate.py apply --plan /tmp/engineering-skills-plan.json --backup-dir ~/.codex/skill-backups/engineering-agents
python3 adapters/codex/install.py status --target-dir ~/.codex/skills
python3 adapters/codex/migrate.py rollback --backup-dir ~/.codex/skill-backups/engineering-agents
```

先审查计划的目标、源版本、原件指纹、新链接与旧名映射，再 apply。原件/维护源变化会拒绝旧计划；重复迁移无变化。旧名仅显式转接统一入口，不保留独立方法或历史项目权限；原双平台入口仍保留微信和 Android 两个范围。

apply 备份完整原件，拒绝同名冲突、旧目录本身或内部的符号链接、目录联接及不支持类型。中途失败尝试恢复本次变化。rollback 先核对事务，保护后来修改、既有链接和无关技能。中断后可重试，保留备份记录。

迁移过的环境在移动仓库或回退版本前，先在原位置 rollback，再 uninstall，避免遗留兼容壳。不要复制业务常量、凭据或个人授权到共享方法。
