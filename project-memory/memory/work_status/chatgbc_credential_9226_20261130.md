---
name: chatgbc-credential-9226-20261130
description: ChatGBCクレデン週次更新の11/30エラー対応(9226未起動)
metadata:
  type: project
---
# 2026-11-30 会社Mac
- 原因: 8:30:05開始時は9226未起動(8:30:16に起動)。11/26はSharePoint 403(別原因、朝の確認で「ログインが必要」あり)。
- 対応: --forceで手動実行→新規4件を反映(Skill/Dify照合一致)、GBC2写しはタイムアウト→単体再実行でOK(v9)。
- 改修: weekly_credential_update.sh は9226が落ちていれば自分で起動(実起動は未テスト)。
- 残: ベトナム dentsuX Vietnam 2025.pptx が読めない(BadZipFile)。実行は8:30でログイン前に走る可能性(コメントは9:10)。
Status: done
- 追記: 本人指示で実行時刻を平日9:00に変更(plist再読込済み)。dentsuX Vietnam 2025.pptxは無視(警告から除外)。safety=blocked表示は本人の画面では問題なし→今後は残課題として挙げない。
