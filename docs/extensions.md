# 扩展包

本仓库采用核心与扩展分区维护：内置领域扩展位于 [extensions/](../extensions/README.md)，复用仓库根目录的共享运行约定，默认不随核心安装；同时也支持安装仓库外的第三方本地扩展目录。安装器只读清单并建立链接，不下载或执行包内脚本。扩展内的方法不增加用户授权。

以下命令均从仓库根目录运行。安装内置扩展时可直接传扩展名（如 `example`）或 `extensions/example`；安装外部扩展时传包目录路径。可为后三条命令指定同一个 `--target-dir`。

```sh
python adapters/install.py check --extension <name-or-path>
python adapters/install.py install --extension <name-or-path>
python adapters/install.py status --extension <name-or-path>
python adapters/install.py uninstall --extension <name-or-path>
```

不传 `--extension` 时只操作核心。安装后新开宿主会话，按宿主语法显式调用入口名（如 Codex 中使用 `$se-example`）。保留包目录直到卸载。更新包之前用旧清单卸载，失败时可用旧版本重装。多个扩展分开操作，同名冲突不会覆盖已有内容。

若新版核心与旧扩展重名，先用原扩展目录执行上面的卸载命令，再安装核心。卸载仍会核对链接指向，保留已由核心或其他来源接管的同名入口。

## 包结构

`catalog.json` 使用核心相同的清单格式，另需小写字母、数字和连字符组成的 `extension`。示例仅展示结构。

```json
{
  "format_version": 1,
  "extension": "example",
  "version": "1.0.0",
  "entries": [
    {
      "name": "se-example",
      "kind": "skill",
      "path": "skills/example",
      "requires": []
    }
  ]
}
```

每个入口必须包含 `SKILL.md`（元数据中的 `name` 与清单一致），`agents/openai.yaml` 为可选的 Codex 展示元数据。仓库内置扩展直接复用根目录 `references/runtime.md`，在各自扩展目录维护专用参考、来源与验证记录；仓库外独立包则随包自备所需参考。入口标识不能与核心重复，依赖只能指向同包入口。安装和卸载依照实际链接来源判断归属。

## 核心边界

- 核心区（根目录除 `extensions/` 外）只保留可移植的方法、通用工具和隔离样例。真实项目材料、特定领域规则及其兼容别名不得进入核心区。旧提交保留原始历史。
- 扩展区（`extensions/<name>/`）承载按领域拆分的可选扩展包，按需独立安装，同样禁止包含绝对用户路径、私有凭据或未登记入口。
- `python -m unittest discover -s tests -v` 在本地和 CI 执行分区边界检查。核心区扫描 Git 跟踪的文件名与正文，拒绝外部项目仓库引用、用户绝对路径、未登记入口和已知专用标记；扩展区检查目录结构、清单登记、链接解析与用户绝对路径。新增文件先暂存再检查。
- 为避免把原词写回仓库，回归词表只保存 NFKC 规范化并忽略大小写后的字符数和 SHA-256 前 16 位十六进制指纹。添加标记时在本地用测试文件中的 `normalize` 和 `fingerprint` 生成，按长度登记。指纹用于识别已知回归，不适合保存秘密。
- 自动检查无法判断所有新语义。评审时检查任务规则是否由目标环境提供，举例和验收是否能脱离具体产品重放。新领域需求在扩展中实现。
