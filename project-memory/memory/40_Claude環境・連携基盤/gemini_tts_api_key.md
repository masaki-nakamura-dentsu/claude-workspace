---
name: gemini-tts-api-key
description: Gemini TTSの無料枠APIキーは個人Macのキーチェーン(GEMINI_API_KEY)。使い方・上限・同一モデルで通すルール
metadata:
  type: reference
---

2026-11-30、本人がAPIキーを渡し「次回からあなたが使えるように設定して」と依頼。個人Mac(ICPTokyo2022)のキーチェーンに保存(service `GEMINI_API_KEY`、account `gemini`)。他のマシンには無い。キー本体はファイル・メモ・出力に書かない。

- 取得: `security find-generic-password -s GEMINI_API_KEY -w`(変数に入れて使い、表示しない)
- 実装例: `.claude-sync/Scripts/gemini_tts_compare/compare.py`(4モデルで同じ文をWAV化、2026-11-30に4本とも生成成功)
- 無料枠: モデルごとに3回/分・1万トークン/分・10回/日。2.5 Pro TTSは使えない。AI Studioの画面(Playground)は支払い設定が必要なのでAPIで呼ぶ
- 無料枠の入力はGoogleの製品改善に使われるので、会社・クライアントの情報は送らない
- 支払い情報は設定しない(課金は事前確認)

**同じ作品は同じモデルで通す。** Why: 本人が聞き比べ、同じ声(Kore)でもモデルで感情表現と声の感じが違うと確認した。How to apply: 続きの音声や修正は前回と同じモデルを使い、使ったモデル名と声を作業ログに残す。
