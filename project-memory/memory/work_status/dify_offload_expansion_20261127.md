---
name: dify-offload-expansion-20261127
description: Difyに分散できる作業の追加調査。提案済み、本人の回答待ち
metadata:
  type: project
---
Status: done
- 2026-11-27 Difyのモデル/ツール一覧と直近30日のツール利用量を調査し、提案を返した。構築は未着手。詳細は [[dify_llm_backend]]。
- 2026-11-27 dify_web.py / dify_ask.py を構築・テスト、CLAUDE.mdに追記。個人Macのキー設置は未依頼。
- 2026-11-27 14:45 個人Macのキー設置を task-038 / appr-001 で依頼。ペトが携帯に選択肢(承認する/却下/保留)を提示済み、期限11/28 14:45。次の確認: claude_relay/approvals/done/appr-001.result.md と personal_mac_inbox の task-038 Result。
- 2026-11-27 appr-001 の結果確認: 完了通知だが未実行(個人Macのキー web_gemini/web_gpt 未発行、dify_web/dify_ask 未確認、task-038 は pending)。無人実行で node / localhost curl が承認待ちになったため。対話実行か、approval_runner.py を直して再承認かを本人に確認中。
- 2026-11-27 15:20 本人が案2を選択。approval_runner.py を修正(PATHに/opt/homebrew/bin追加、cwdをワークスペース直下に、最終行 RESULT: ok でなければ未完了扱い。旧版 approval_runner_bak_20261127.py)。個人Macでの動作は未確認。appr-002(期限11/28 15:19)をペトに依頼済み。次の確認: approvals/done/appr-002.result.md と task-038。
- 2026-11-27 15:24 appr-002 成功(RESULT: ok)。個人Macのキー設置と dify_web/dify_ask の確認が完了、task-038 は done。runner修正は個人Macで動作確認できた。残り: 個人Macの .claude/settings.local.json に Write(.../line_claude_bridge/**) の無効な許可ルール警告(未対応)。Status: done
- 2026-11-27 本人指示で個人Macの許可ルール修正を task-039 に登録(会社Macからはファイルに届かない)。個人Macの対話セッションで実行待ち。
- 2026-11-27 task-039 完了を確認(個人Macの無効な Write ルールを削除、同じ場所の Edit ルールは既存。控え settings.local.json_bak_20261127)。Status: done
- 2026-11-27 画像生成アプリの公開前チェックエラーを調査: 公開版は正常動作、修正は未実施(本人に確認)。Status: done
