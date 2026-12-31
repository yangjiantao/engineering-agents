# 多宿主接入说明

本仓库的核心角色与技能遵循开放的 `SKILL.md` 规范（`name` + `description` frontmatter），与具体 AI 工具解耦。任意支持 Agent Skills 的宿主均可接入复用。

## 通用安装器

```sh
python adapters/install.py check
python adapters/install.py install --host agents
python adapters/install.py status --host agents
```

Linux、macOS 和 WSL 使用 `python3`。自定义安装目录时给 `install`、`status`、`uninstall` 传相同的 `--target-dir`（显式传入时优先于 `--host`）。扩展包按需追加 `--extension <name-or-path>`，详见[扩展说明](../docs/extensions.md)。

## 宿主预设速查

| 宿主 | `--host` 预设 | 默认目录 | 显式调用与适配说明 |
| --- | --- | --- | --- |
| 开放 Agent Skills 宿主（含 Antigravity） | `agents` | `~/.agents/skills` | 直接自然语言描述任务；独立反例评审使用干净、不继承主会话结论的只读子 Agent |
| Codex | `codex` | `~/.agents/skills` | 支持 `$se-product-owner` 显式调用；档位映射与项目配置模板见 [Codex 适配说明](codex/README.md) |
| Claude Code | `claude` | `~/.claude/skills` | 项目上下文可沿用目标项目 `CLAUDE.md` 或 `AGENTS.md` |
| 其他工具 / 项目级目录 | 不限 | `--target-dir <dir>` | 指向目标宿主扫描的技能目录即可，兼容符号链接与 Windows 目录联接 |

各宿主的项目级推理默认值、子 Agent 参数名和会话信任规则互不相同。接入目标项目时，仅在用户明确授权下按对应宿主文档最小补齐缺失配置，保留已有设置。
