---
name: feedback_long_jobs_resumable
description: 長時間の自動処理は、Macが落ちても続きから再開できるように作る(段階ごとの完成印・途中ファイルは.part・launchdで自動再開)
metadata:
  type: feedback
---

長時間の処理(文字起こし・レンダリング・大量翻訳など)は、途中でMacが落ちても再開できる作りにする(2026-12-16、BX塾動画の英語化で指示)。

**Why:** 数時間かかる処理で、落ちるたびに最初からやり直しになるのを避けたい。

**How to apply:**
- 段階ごとに出力の有無で「済み」を判定して飛ばす。完成印は `log/state/*.done`。
- 書き出しは `*.part` / `*.tmp` に書き、完成後に改名する。途中で落ちた不完全ファイルを完成扱いにしない。
- 細かい単位(10分チャンク、40件ごと等)でキャッシュを保存する。
- `tool/resume.sh` を launchd(`~/Library/LaunchAgents/com.bxen.resume.plist`、5分間隔、AbandonProcessGroup必須)で呼び、全部終わったら自動で止める。長時間処理は `caffeinate -i` 配下で動かす。
- 実例: BX塾動画の英語化(`Work/GBC_戦略企画部/GBC_BX/20261216資料英語化/作業/tool/`)。関連 [[feedback_work_inside_dropbox_only]] [[feedback_long_job_progress_reporting]]
