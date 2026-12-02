#!/usr/bin/env python3
"""PreToolUse hook for Read, active only in Brain Chat's saver mode (Pro plans, BRAIN_SAVER=1).

Blocks whole-file reads of big files and PDFs so one read cannot eat a large slice of the
usage limit. Reads with offset/limit or pages, images and small files go through untouched.
"""
import json
import os
import sys

if os.environ.get("BRAIN_SAVER") != "1":
    sys.exit(0)

try:
    data = json.load(sys.stdin)
except Exception:
    sys.exit(0)
args = data.get("tool_input") or {}
path = args.get("file_path") or ""
if not path or args.get("limit") or args.get("offset") or args.get("pages") or not os.path.isfile(path):
    sys.exit(0)

ext = os.path.splitext(path)[1].lower()
if ext in {".png", ".jpg", ".jpeg", ".gif", ".webp", ".heic"}:
    sys.exit(0)
size = os.path.getsize(path)
reason = None
if ext == ".pdf" and size > 400_000:
    reason = ("Saver mode: this PDF is large. Read it a few pages at a time with the pages option (for example "
              "pages: \"1-5\"), and save the useful facts into a short notes file so later chats read that instead.")
elif ext != ".pdf":
    try:
        with open(path, "rb") as f:
            lines = sum(1 for _ in f)
    except Exception:
        lines = 0
    if lines > 1500 or size > 150_000:
        reason = (f"Saver mode: this file is big ({lines} lines). Grep for what you need, or read a section with "
                  "offset and limit, instead of reading the whole file.")
if reason:
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                             "permissionDecision": "deny",
                                             "permissionDecisionReason": reason}}))
