---
name: dropbox-external-share-audit-20261116
description: Dropbox外部共有(公開リンク/社外共有フォルダメンバー)の棚卸し。取得方法と結果
metadata:
  type: project
---
Status: done (一覧提示まで。権限削除は未実施・本人判断待ち)

- 取得: 会社Mac 9226のdropbox.comタブ経由で内部API `/2/sharing/alpha/list_shared_links`(cursorページング)、`/2/sharing/list_folders`+`list_folder_members`。ヘッダに `x-dropbox-uid`/`x-csrf-token`/`x-dropbox-path-root` が必要(ページ発のリクエストからコピー)。
- 結果: 全リンク439件中、リンクを知る全員=56件(パスなし10)。社外メンバー: 参加済み44人+招待中1人、電通他ドメイン/別team 40人。停止済みdentsuアカウント66。
- 出力: Claude作業フォルダ/Dropbox外部共有リスト_20261116.xlsx。個人アドレス maxakisan@gmail.com は除外。
