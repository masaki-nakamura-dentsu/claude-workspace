---
name: feedback_file_names_as_clickable_links
description: 返答でファイル名を出すときは必ずクリックで開けるMarkdownリンク形式にする
metadata:
  type: feedback
---
ファイル名・フォルダを返答に書くときは、必ず `[名前](パス)` のリンク形式にして、ユーザーがクリックで開けるようにする。ワークスペース外(OneDrive等)は絶対パスを `file://` でURLエンコードして書く。pptx/twbx等はリンクからそのまま既定アプリで開ける。
**Why:** 2026-11-17 Smart-KINMU対応で、パスがただの文字列だと開く手間がかかると指摘された。
**How to apply:** 全作業共通。バッククォートだけでファイル名を出さない。
