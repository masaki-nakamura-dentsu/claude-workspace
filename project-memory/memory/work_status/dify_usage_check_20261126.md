# Dify Sonnet利用状況の確認
Status: done
2026-11-26 会社Mac: Sonnet呼び出し成功を確認。dify_llm.pyの既定がhaiku(会社Macはhaiku.key無し)だったためsonnetに変更・疎通OK。画像は現アプリ未対応(file_upload無効・画像入力なし)、対応は本人の返事待ち。
2026-11-26 画像対応完了: 画像用Difyアプリ作成・公開・vision.key設置、dify_llm.py -i 追加。テスト画像1枚/2枚と文章のみで疎通OK。
2026-11-26 個人Mac用 setup_vision_key.js と relay task-035 を作成、CLAUDE.mdのDifyルール更新。個人Macでの実行は未了。
2026-11-26 会社Mac: 画像直読み防止hook(Scripts/hooks/block_image_read.py)を作成・settings.json登録(控え settings.json.bak_20261126)。個人Macは未登録。
2026-11-26 会社Mac: 個人Mac向けにhook登録を personal_mac_inbox task-036 として依頼(task-035は完了済み)。
2026-11-26 task-036 完了確認(個人Macは拒否・1回許可とも動作OK)。Status: done
