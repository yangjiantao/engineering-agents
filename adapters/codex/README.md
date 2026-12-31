# Codex 适配说明

本目录承载面向 Codex 的可选适配信息与配置模板；核心角色、技能与公共方法不依赖 Codex。

## 安装与调用

推荐使用通用安装器（兼容旧命令 `python adapters/codex/install.py`）：

```sh
python adapters/install.py check
python adapters/install.py install --host codex
python adapters/install.py status --host codex
```

Windows 下如使用 `python3` 请换为 `python`。默认链接到 `~/.agents/skills`。新开 Codex 会话后可直接用自然语言触发，或使用 `$se-product-owner` 等显式语法指定入口。

仓库内各入口保留的 `agents/openai.yaml` 为 Codex 可选展示元数据，核心安装器不再强制要求。

## 推理档位与委派参数映射

对应[通用推理与验收原则](../../references/reasoning.md)，在 Codex 中的建议映射如下：

| 通用场景 | 通用档位 | Codex `reasoning_effort` |
| --- | --- | --- |
| `lookup` | `standard` | `medium` |
| `routine` | `high` | `high` |
| `complex` | `high+` | `xhigh` |
| `deep` | `deep` | `max` |
| `parallel` | `parallel-high` | `ultra` |

- 主会话与计划模式建议默认 `xhigh`（见 [config.toml.example](config.toml.example)）。仅在目标项目受信任且已获授权配置时，向目标项目的 `.codex/config.toml` 补齐缺失项，保留已有设置与注释，不调整信任状态。
- 创建子 Agent 时显式传入 `reasoning_effort` 并沿用当前模型。涉及高风险改动的独立只读反例评审，显式使用 `fork_turns="none"`，仅传递目标、差异与独立规则，不附带主会话的倾向性结论。
