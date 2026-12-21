"""按子任务和运行时能力选择委派参数。调用者负责确认委派权限及复核结果。"""

from __future__ import annotations

import argparse
import json


SCENARIOS = {
    "lookup": "medium",
    "routine": "high",
    "complex": "xhigh",
    "deep": "max",
    "parallel": "ultra",
}
SERIAL = ("low", "medium", "high", "xhigh", "max")


def choose_effort(
    scenario: str,
    supported: list[str],
    *,
    high_risk: bool = False,
    escalate_from: str | None = None,
    requested: str | None = None,
) -> str | None:
    """返回可传给创建工具的档位。None 表示留给主会话处理。"""
    target = SCENARIOS[scenario]
    if escalate_from is not None and escalate_from not in SERIAL:
        return None
    if requested is not None:
        if requested == "ultra" and scenario != "parallel":
            return None
        if escalate_from is not None and requested != "ultra":
            if requested not in SERIAL or SERIAL.index(requested) <= SERIAL.index(escalate_from):
                return None
        return requested if requested in supported else None
    if target == "ultra":
        return target if target in supported else None

    minimum = SERIAL.index(target)
    if high_risk:
        minimum = max(minimum, SERIAL.index("xhigh"))
    if escalate_from is not None:
        minimum = max(minimum, SERIAL.index(escalate_from) + 1)
    # 单项任务不能因为缺少合适档位就扩大并行范围。
    return next((level for level in SERIAL[minimum:] if level in supported), None)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenario", choices=SCENARIOS)
    parser.add_argument("--supported", nargs="*", required=True, help="模型与委派工具共同支持的档位")
    parser.add_argument("--high-risk", action="store_true", help="错误后果严重或难以验证")
    parser.add_argument("--escalate-from", help="判断失效后需要提升的原档位")
    parser.add_argument("--requested", help="用户为该子任务明确指定的档位")
    args = parser.parse_args()
    effort = choose_effort(**vars(args))
    result = {"reasoning_effort": effort} if effort else {"action": "main"}
    print(json.dumps(result))


if __name__ == "__main__":
    main()
