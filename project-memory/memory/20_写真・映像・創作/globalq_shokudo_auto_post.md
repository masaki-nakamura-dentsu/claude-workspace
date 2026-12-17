---
name: globalq_shokudo_auto_post
description: Global Q食堂 日替わり投稿(11/17〜11/30)の自動投稿の構成(launchd・スクリプト・状態ファイル)
metadata:
  type: project
---
2026-11-16設定。会社Mac(d14461)で、Mac蓋閉じでも自動投稿(caffeinate -dis常駐=AC接続前提)。
- launchd `com.nakamura.globalqpost`(StartCalendarInterval 9:00 × 11/17,18,19,20,25,26,27,30) → `~/GlobalQPost/run.sh` → `post_daily.js [YYYYMMDD]`。
- 投稿内容 `~/GlobalQPost/posts/YYYYMMDD.json`(件名+本文、投稿文案_04から生成)、画像 `banners/`。11/25以降は「提供なし」注記なし。
- Teams GBC一般=本人名義(9226、新規タブ、件名欄+@GBCメンション+画像、下書きが残っていれば自動破棄)。Viva=Global Q名義(9232)。二重投稿防止=同件名の存在確認+`state/日付.teams|viva`。失敗は2回再試行しTeams webhookで[ERROR]、成功は[DONE]。ログ `logs/`。
- `DRY=1 node post_daily.js 日付` で送信せず入力確認(スクショ logs/dry_*.png)。ONLY=teams|viva で片方のみ。
- 注意: 9226/9232が落ちていれば自動起動するがログイン切れ・MFAの場合は失敗→通知。バッテリー駆動の蓋閉じはスリープして実行されない。
関連 [[globalq_shokudo_viva_daily_banner_20261116]] [[feedback_globalq_shokudo_post_format]]

## 2026-11-20 更新(Teams送信中固まり→確認モード化)
- 11/20: Teamsが画像アップロード中で「送信中」のまま固まり(スクリプトは「件名が画面にある」だけで成功扱いしていた)。11/20分Teamsは見送り(state=skip)。Vivaは投稿済み。
- 修正: 成功判定を「送信中表示なし＋進捗バーなし」に、送信前に添付アップロード完了待ち、起動時 `#loading-screen` 消滅待ち。旧版 `post_daily_bak_20261120.js`。
- **Teamsは確認モードが既定**: 入力・画像添付まで行い投稿ボタンは押さず、タブを残し[WAIT]通知→本人が確認して押す(`AUTO_SEND=1`で従来の自動送信)。Vivaは従来どおり自動。
- 次回実行: 11/25(水)9:00 → 26 → 27 → 30。23・24日は予定なし(祝日・休み)。
- 懸念: 9226ブラウザに11/20の「送信中」ゴースト(ブラウザ内保存)が残り、新規投稿画面が開かない可能性。25日に失敗したらサイトデータ消去(要再ログイン)を検討。
