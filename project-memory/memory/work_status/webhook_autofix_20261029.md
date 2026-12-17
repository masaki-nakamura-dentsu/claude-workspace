
## 2026-10-29 13:00 外務省危険Lv 取得失敗 (N650893)
- 直接curlは全サイト(google含む)タイムアウト、proxy1.dentsu.co.jp:8080経由は200。一過性のネットワーク/プロキシ障害と判断。修正なし。
- スクリプト再実行1回で OK(国483/地域281/都市255、アップロード200)。
- Status: done

## 2026-10-29 21:16 メール同期停止 (20261029094926526-619598.txt ほか計6件)
- sync_power_automate_export.py を手動再実行1回: 6件が EDEADLK(Errno 11) でskip、他は新規なし。ファイルは OneDrive 上で `compressed,dataless`(未ダウンロード)。`open -g` でも hydrate されず。OneDrive/FileProvider プロセスは稼働中。
- 判定: このマシンの無人実行では直せない(OneDrive File Provider側)。ユーザー対応依頼。スクリプト変更なし。
- Status: blocked (要ユーザー対応)

## 2026-10-30 05:20 メール同期停止 (20261029180132351-753946.txt ほか dataless 9件)
- 手動再実行1回: 同じ EDEADLK(Errno 11)。OneDrive Inbox に dataless が9件。スクリプト変更なし。
- Status: blocked (要ユーザー対応: 対話セッションで手動実行 / OneDriveで「このデバイス上に常に保持」)
