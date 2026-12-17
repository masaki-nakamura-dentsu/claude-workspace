#!/bin/bash
# ChatGBC週次改善提案: 毎週水曜朝、他社事例を調べて改善案をTeamsに通知する(2026-11-11 中村さん依頼)。
# 開始は2026-11-18(今週はマッキンゼー資料ノウハウの組み込みを優先)。
# 会社Mac(d14461)・個人Mac(ICPTokyo2022)どちらにも入れられるが、同じ週の二重実行は提案ファイルの有無でガードする。
set -u
[ -f "$HOME/.zshenv" ] && source "$HOME/.zshenv"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../notify/teams_notify.sh"
export PATH="$HOME/.npm-global/bin:/opt/homebrew/bin:/usr/local/bin:$PATH"

TODAY="$(date +%Y%m%d)"
START_DATE="20261118"
LOG_DIR="$SCRIPT_DIR/logs"; PROPOSAL_DIR="$SCRIPT_DIR/proposals"
mkdir -p "$LOG_DIR" "$PROPOSAL_DIR"
RUN_LOG="$LOG_DIR/run_${TODAY}.log"
JOB="ChatGBC提案"

if [ "$TODAY" -lt "$START_DATE" ] && [ "${1:-}" != "--force" ]; then
    echo "[$TODAY] before start date $START_DATE, skip" >> "$RUN_LOG"; exit 0
fi
# 今日(または過去4日以内)に提案済みならスキップ(他Macが実行済みの場合を含む)
RECENT="$(find "$PROPOSAL_DIR" -name '*_ChatGBC改善提案.md' -mtime -4 2>/dev/null | head -1)"
if [ -n "$RECENT" ] && [ "${1:-}" != "--force" ]; then
    echo "[$TODAY] skip: recent proposal exists ($RECENT)" >> "$RUN_LOG"; exit 0
fi

CLAUDE_BIN="$(ls -d "$HOME"/.vscode/extensions/anthropic.claude-code-*/resources/native-binary/claude 2>/dev/null | sort -V | tail -1)"
if [ -z "$CLAUDE_BIN" ]; then
    notify_teams ERROR "$JOB" "claudeが見つからない" "VS Code拡張のclaudeバイナリが見つかりません" "$RUN_LOG"; exit 1
fi

MEMORY_DIR="$(ls -d "$HOME"/.claude/projects/*/memory 2>/dev/null | while read -r m; do [ -d "$m/work_status" ] && [ -f "$m/MEMORY.md" ] && echo "$m"; done | head -1)"
PROMPT="$(sed -e "s#{{MEMORY_DIR}}#$MEMORY_DIR#g" -e "s#{{PROPOSAL_DIR}}#$PROPOSAL_DIR#g" -e "s#{{TODAY}}#$TODAY#g" "$SCRIPT_DIR/prompt_template.md")"

OUTPUT="$("$CLAUDE_BIN" -p "$PROMPT" --allowedTools "Read Write Edit Glob Grep WebSearch WebFetch" 2>>"$RUN_LOG")"
RC=$?
echo "$OUTPUT" >> "$RUN_LOG"

if echo "$OUTPUT" | grep -qi "weekly limit\|usage limit\|hit your limit"; then
    notify_teams WARN "$JOB" "利用上限で未実行" "利用上限のため今週の提案が作れませんでした" "$RUN_LOG"; exit 0
fi
OUTFILE="$PROPOSAL_DIR/${TODAY}_ChatGBC改善提案.md"
if [ $RC -ne 0 ] || [ ! -s "$OUTFILE" ]; then
    notify_teams ERROR "$JOB" "提案を作れず(exit $RC)" "提案ファイルが作成されませんでした" "$RUN_LOG"; exit 1
fi
notify_teams INFO "$JOB" "今週の改善提案" "${OUTPUT:0:700}
全文: $OUTFILE"
