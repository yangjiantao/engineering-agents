# content · 1.0.0

使用本仓库安装器按需安装，在仓库根目录执行以下命令（也可传本包路径）：

```sh
python adapters/codex/install.py check --extension content
python adapters/codex/install.py install --extension content
python adapters/codex/install.py status --extension content
python adapters/codex/install.py uninstall --extension content
```

只安装本包，入口在新会话中按需显式调用。共享运行约定直接复用仓库根目录的[通用执行约定](../../references/runtime.md)。

## 选择任务入口

本页只说明安装。处理任务时，先按任务范围打开相应的 SKILL.md，按需读取其引用，核对本项目的权限和可用环境。

- [`$se-content-operations-lead`](roles/content-operations-lead/SKILL.md) 内容运营负责人
- [`$se-plan-content`](skills/plan-content/SKILL.md) 内容策划与运营复盘
- [`$se-write-and-edit-content`](skills/write-and-edit-content/SKILL.md) 图文写作与编辑
- [`$se-produce-short-video`](skills/produce-short-video/SKILL.md) 短视频策划与制作
