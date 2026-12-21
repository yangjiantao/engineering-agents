# Windows 原生安装验证 · 2026-12-21

计划交付日为 2026-12-21，目标版本分支为 `release-20261221`。远端只有 `main`，经确认从 `origin/main` 的 `cc6d6414710c967a6c9a26c4ca5a6bde82556ff4` 创建 `feature-windows-native-install-20261221`，独立 worktree 位于主仓库的 `../engineering-agents-win-install`。

## 环境与范围

Windows 11（Build 26300），CPython 3.12.14，系统默认代码页 936，Codex CLI 0.179.0。安装和迁移只写入临时目录。原用户技能目录仅做只读核对，已有 32 个指向主仓库的目录联接。原安装器因缺少 `fcntl` 退出，普通目录符号链接创建报 WinError 1314。

候选文件按 Git blob 标识，`install.py` 为 `391bb561ac7d4975ca63f4e034d47cefe7a7ad4d`，`migrate.py` 为 `ce72fafb668a5f697b87472daff39e7f3f646310`。

## 本机结果

| 检查 | 实际结果 |
| --- | --- |
| 目录和自动化测试 | `python adapters/codex/install.py check` 通过，32 个条目。`python -m unittest discover -s tests -v` 通过 39 项，无跳过。包含并发安装、旧入口迁移与恢复、失败回滚，以及中文路径和重定向输出。 |
| 首装与重装 | 在临时用户目录用候选安装器加载 `7966374` 的 0.4.0 目录和入口。首次生成 30 个目录联接，重复安装后 30 个文件标识均未改变。 |
| 更新 | 在两个临时 Git 仓库间执行 `git pull --ff-only`，更新到 `cc6d641` 的 0.5.0 内容。技术负责人入口立即可读到初始化技能。`status` 返回 1，报告缺少 2 项。重新 `install` 只补齐 `se-initialize-project` 和 `se-retrospective`，原 30 个联接不变，`status` 返回 0。再次安装 32 个联接均未替换。 |
| 冲突与卸载 | 同名文件、目录、外部及失效链接均受到保护。卸载移除 32 个本仓库联接，保留无关文件与锁文件。之后 `status` 返回 1，32 项均未安装，重复卸载成功，临时源码仓库保持干净。 |
| Codex 发现 | 使用临时项目的 `.agents/skills` 和隔离的 `CODEX_HOME`，通过本机 `app-server` 的 `skills/list` 强制刷新。按实际路径排除用户已有的同名入口，本候选在安装前、安装后和卸载后分别为 0、32、0 项。安装后全部启用，按返回的入口真实路径逐项读取了共享运行约定。 |

两个历史版本的内容均配合本次候选安装器使用。宿主验证覆盖临时项目级发现，未在真实用户目录执行安装或卸载，未发起模型任务或更改行为场景状态。
