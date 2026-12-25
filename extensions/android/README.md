# android · 1.0.0

使用本仓库安装器按需安装，在仓库根目录执行以下命令（也可传本包路径）：

```sh
python adapters/codex/install.py check --extension android
python adapters/codex/install.py install --extension android
python adapters/codex/install.py status --extension android
python adapters/codex/install.py uninstall --extension android
```

只安装本包，入口在新会话中按需显式调用。共享运行约定直接复用仓库根目录的[通用执行约定](../../references/runtime.md)。

## 选择任务入口

本页只说明安装。处理任务时，先按任务范围打开相应的 SKILL.md，按需读取其引用，核对本项目的权限和可用环境。

- [`$se-release-android`](skills/release-android/SKILL.md) Android 构建与发布
