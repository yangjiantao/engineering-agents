# 独立扩展

扩展是与核心并列、单独维护的本地目录。先核对来源、指令和所需权限，再把可信包解压到长期保留的位置。安装器只读清单并建立链接，不下载或执行包内脚本。扩展内的方法不增加用户授权。

以下命令均从核心根目录运行。将示例路径换为实际包目录。可为后三条命令指定同一个 `--target-dir`。

```sh
python adapters/codex/install.py check --extension /path/to/package
python adapters/codex/install.py install --extension /path/to/package
python adapters/codex/install.py status --extension /path/to/package
python adapters/codex/install.py uninstall --extension /path/to/package
```

不传 `--extension` 时只操作核心。安装后新开会话，用 `$se-example` 这样的入口名显式调用。保留包目录直到卸载。更新包之前用旧清单卸载，失败时可用旧版本重装。多个扩展分开操作，同名冲突不会覆盖已有内容。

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

每个入口包含 `SKILL.md` 和 `agents/openai.yaml`，元数据中的 name 与清单一致。包内自行提供引用的运行约定、参考资料和验证记录。入口标识不能与核心重复，依赖只能指向同包入口。没有默认扩展搜索路径。安装和卸载依照实际链接来源判断归属。

## 核心边界

- 核心只保留可移植的方法、通用工具和隔离样例。真实项目材料、特定领域规则及其兼容别名由调用方管理。旧提交保留原始历史。
- `python -m unittest discover -s tests -v` 在本地和 CI 执行边界检查。扫描 Git 跟踪的文件名与正文，包括来源、测试和历史报告。新增文件先暂存再检查。拒绝外部项目仓库引用、用户绝对路径、未登记入口和已知专用标记。扩展在仓库外维护。
- 为避免把原词写回仓库，回归词表只保存 NFKC 规范化并忽略大小写后的字符数和 SHA-256 前 16 位十六进制指纹。添加标记时在本地用测试文件中的 `normalize` 和 `fingerprint` 生成，按长度登记。指纹用于识别已知回归，不适合保存秘密。
- 自动检查无法判断所有新语义。评审时检查任务规则是否由目标环境提供，举例和验收是否能脱离具体产品重放。新领域需求在扩展中实现。
