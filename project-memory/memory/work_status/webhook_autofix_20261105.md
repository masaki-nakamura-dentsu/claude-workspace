
## 2026-11-05 21:15 Salesforce QBR DL(個人Mac) 9回再試行で18本未取得(autofix)
Status: done(修正済み・手動再実行で回復)
- 原因: 11/4 09:49 JST以降の全試行で download.saveAs ENOENT(Playwrightの一時artifactが消える)。共有ブラウザ(9231)の状態不良による一過性。スクリプト・ストレージ(空き41GB)は正常。
- 対応: スクリプトは未変更。1本テスト→成功、続けて --retry-missing で全体再実行→18/18成功(21:12〜21:15)。再実行計2回。
- 注意: 手動実行時は NODE_PATH=$HOME/.local/share/claude-playwright/node_modules と /usr/local/bin/node が必要。
- 確認: Salesforce書き出し配下の各フォルダに 2026-11-05-21-* のxlsxがある。次回の定時実行で failover_log に「処理済み」が出ればOK。
