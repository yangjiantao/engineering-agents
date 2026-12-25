# 内置扩展包

本目录在仓库内统一维护按领域拆分的可选扩展包，与根目录通用核心分区管理，公共执行约定直接复用[通用执行约定](../references/runtime.md)。默认安装不会包含这些扩展，请按需逐包安装。

历史独立打包评估（0.6.0 核心与 1.0.0 扩展包）：共 10 个不同场景，首次通过 8 项；S21、R12 修正入口后复验并回归 R10 与 S22 全部通过（组合场景 R08 计一次）。并入 Monorepo 复用 0.7.0 共享运行约定后，各包历史记录保留原基线说明。

## 目录

- [game-design](game-design/README.md) · [评估](game-design/evals/results.md)
- [wechat](wechat/README.md) · [评估](wechat/evals/results.md)
- [android](android/README.md) · [评估](android/evals/results.md)
- [content](content/README.md) · [评估](content/evals/results.md)

## 安装方式

在仓库根目录传入内置扩展名（或传自定义外部扩展目录路径）：

```sh
python adapters/codex/install.py check --extension android
python adapters/codex/install.py install --extension android
python adapters/codex/install.py status --extension android
python adapters/codex/install.py uninstall --extension android
```
