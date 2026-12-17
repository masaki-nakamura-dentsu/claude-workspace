#!/usr/bin/env python3
"""PreToolUse(Read): 画像の直接読み込みを止め、Dify(dify_llm.py -i)へ誘導する。

例外: 細部の確認が必要なときは `touch ~/.claude/allow_image_read` の直後に1回だけ読める(5分有効)。
Mac以外・vision.keyが無いマシンでは何もしない。
"""
import json
import os
import sys
import time

EXTS = (".jpg", ".jpeg", ".png", ".gif", ".webp", ".heic", ".heif", ".bmp", ".tif", ".tiff")
FLAG = os.path.expanduser("~/.claude/allow_image_read")
KEY = os.path.expanduser("~/.config/dify_llm/vision.key")
SCRIPT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "dify_llm", "dify_llm.py")


def main():
    path = json.load(sys.stdin).get("tool_input", {}).get("file_path", "")
    if not path.lower().endswith(EXTS):
        return
    if sys.platform != "darwin" or not os.path.exists(KEY):
        return
    try:
        fresh = time.time() - os.path.getmtime(FLAG) < 300
        os.remove(FLAG)
        if fresh:
            return
    except OSError:
        pass
    reason = (
        "画像の直接読み込みは止めています。Difyに渡してください: "
        f'python3 "{SCRIPT}" -i "{path}" "指示" (-iは最大5枚)。'
        "縮小(長辺2000px)では足りない細部の確認、またはDifyが失敗したときだけ、"
        "`touch ~/.claude/allow_image_read` を実行してから読み直す(1回限り)。"
    )
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": reason,
    }}, ensure_ascii=False))


if __name__ == "__main__":
    main()
