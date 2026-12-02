#!/usr/bin/env python3
"""PreToolUse-хук: не пускает опасные команды. Код 2 = отказ."""

import json
import sys

FORBIDDEN = [
    "git push origin main",
    "git commit",
    "rm -rf /",
    "curl ",
]


def main() -> int:
    try:
        event = json.load(sys.stdin)
        command = event["tool_input"]["command"]
        for pattern in FORBIDDEN:
            if pattern in command:
                print(f"запрещено: {pattern}", file=sys.stderr)
                return 2
    except Exception:
        # хук не должен мешать работе, если что-то пошло не так
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
