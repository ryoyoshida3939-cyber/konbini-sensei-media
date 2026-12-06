#!/usr/bin/env bash
# 承認ファイル（Threads・Pinterestの投稿承認）を main へ直接 push させない。承認はPRのマージだけ（CLAUDE.md 運営の原則1）。
input=$(cat)
cmd=$(printf '%s' "$input" | python3 -c 'import json,sys; print(json.load(sys.stdin).get("tool_input",{}).get("command",""))' 2>/dev/null)
case "$cmd" in *"git"*"push"*) ;; *) exit 0;; esac
printf '%s' "$cmd" | grep -Eq '(:|\s)(refs/heads/)?main(\s|$)|HEAD:main' || exit 0
root=$(git rev-parse --show-toplevel 2>/dev/null) || exit 0
if git -C "$root" diff --name-only origin/main...HEAD 2>/dev/null | grep -Eq '^social/(threads|pinterest)-approved/[^/]+\.json$'; then
  echo "承認ファイル（social/threads-approved・social/pinterest-approved）は main へ直接 push できません。承認PRを作ってください（スキル approval-pr）。" >&2
  exit 2
fi
exit 0
