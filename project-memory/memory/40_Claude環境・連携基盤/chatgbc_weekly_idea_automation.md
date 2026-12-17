---
name: chatgbc-weekly-idea-automation
description: 毎週水曜8:00にChatGBCの改善提案(他社事例のWeb調査→3案+おすすめ1案)をTeams通知する自動ジョブ。開始2026-11-18
metadata:
  type: project
---
2026-11-11、中村さんの依頼: ChatGBCは「常に進化している」感を出すため毎週1機能を追加したい。水曜に他社の方法・他サービスを調べ、改善ポイントを提案する。今週(11/11)はマッキンゼーの資料作りノウハウ組み込み中なので、開始は来週(2026-11-18)から。
- 場所: `.claude-sync/Scripts/ChatGBCWeeklyIdea/`(run_weekly_idea.sh / prompt_template.md / proposals/ / logs/)
- launchd: `com.nakamura.chatgbcweeklyidea`(水曜8:00、会社Macに登録済み)。開始日前は自動スキップ(START_DATE=20261118)。`--force`で手動実行可
- 出力: proposals/YYYYMMDD_ChatGBC改善提案.md + Teams(INFO、件名「[INFO] ChatGBC提案: 今週の改善提案」)。過去提案を読んで重複を避ける
- 提案のみ。実装・ChatGPT/Dify反映・課金は行わない。二重実行は直近4日の提案ファイル有無でガード
**Why:** 社内で継続的に改善されていると見せるため。
**How to apply:** 採用/見送りが決まったら proposals/ の該当ファイルに追記して次回提案に反映。会社Mac停止時は個人Macにも同plistを入れられる。関連[[memory-weekly-review-automation]] [[teams-webhook-powerautomate]]
