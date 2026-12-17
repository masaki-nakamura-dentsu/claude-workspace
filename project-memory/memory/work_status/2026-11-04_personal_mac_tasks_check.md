# 個人Macタスク確認 (2026-11-04)
Status: done

- company_mac_inbox の pending 2件を処理: task-gmail-cli=done(本人がアプリパスワード登録、CLI動作確認OK) / task-sf-parallel=cancelled(会社Macは10/30から並行化済み)。
- 09:00起動のSalesforceパイプラインが停止(CPU99%で21分)していたため、許可を得て強制終了→手動再実行。19件成功/失敗0。
- 反省: pipeline.lock を消した後、別ジョブ download_full_history.py がロックを取っていたのに再度消して同時実行してしまった。ロック削除前に、PIDが何のプロセスか確認する。
