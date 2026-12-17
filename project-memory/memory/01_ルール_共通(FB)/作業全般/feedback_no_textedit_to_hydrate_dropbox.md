---
name: feedback-no-textedit-to-hydrate-dropbox
description: Dropboxオンライン専用ファイルのDLにTextEditで開く方法を使わない(エラーダイアログが画面に大量に出る)
metadata:
  type: feedback
---

Dropboxオンライン専用ファイルを落とすために `open -g -j -a TextEdit <多数のファイル>` をしない。

**Why:** 2026-12-01、mp4などで「テキストエンコーディングに対応していません」のダイアログがファイル数だけ本人の画面に出て、エラーかと心配させた(`-j` で隠してもダイアログは出る)。

**How to apply:** 動画・画像・Officeなどのバイナリはその形式を黙って開ける手段を1件で試して画面に何も出ないことを確かめてから一括する。出る可能性があるなら事前に一言伝える。関連: [[long_job_progress_reporting]]

**確立した方法(2026-12-01 個人Mac)**: `.claude-sync/Scripts/dropbox/hydrate.swift`(NSFileCoordinatorで読むだけ)を `swiftc -o /tmp相当/hydrate hydrate.swift` でビルドし、`hydrate <ファイル..>`。動画・画像も画面表示なしで実体化できた(mp4 200件超)。`cat`では落ちない。まずこれを使う。
