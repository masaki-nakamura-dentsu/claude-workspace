---
name: crosstable_node_path_fix_20261104
description: Crosstable月次更新のlaunchd失敗(node未検出)の修正と検証ログ
metadata:
  type: project
---
Status: done

- 2026-11-04 17:20 launchd実行で `[Errno 2] ... 'node'`。update_crosstable.py に node 実体パス解決(`shutil.which` → /usr/local/bin/node 等)を追加済み。
- 最小PATH(/usr/bin:/bin)で download_latest_settei_list.js 単体・run_update 全体を検証、エラーなし(10月分は取込済みで0件追加)。
- 未検証: 行追加→保存/再計算/Power BI更新/Teams OK通知(次回11月分の自動実行で初確認)。
- 状態ファイル・Crosstable本体は未変更。
