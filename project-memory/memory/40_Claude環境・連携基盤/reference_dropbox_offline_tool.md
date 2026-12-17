---
name: reference_dropbox_offline_tool
description: Dropboxオンライン専用ファイルを自分でオフライン化するコマンド(dbx_offline.py)と、オンライン専用に戻す手段がない件
metadata:
  type: reference
---

- オフライン化(実体化): `python3 ~/ICPTokyo2022\ Dropbox/中村正樹/.claude-sync/Scripts/dropbox/dbx_offline.py [--list] <ファイル|フォルダ>`。フォルダは再帰、`com.dropbox.placeholder` 付きのみ対象。中身は hydrate.swift(NSFileCoordinator)。2026-12-13 に Piano/ で4件成功を確認。
- オンライン専用に戻す: `dbx_offline.py --online <パス>`(中身は ~/.local/bin/onlineonly = Zamua/onlineonly を監査・修正した版。ソースと AUDIT.md は Scripts/dropbox/onlineonly_src)。Dropbox Finder連携のMachポート経由。2026-12-13 に往復テストOK。ルート丸ごと/同期フォルダ外/error状態は拒否。別Macでは再ビルドが必要(make onlineonly)。
- 注意: テストでも `com.dropbox.placeholder` xattr を手で付けない(実体ファイルが偽のオンライン専用扱いになる)。

- 会社Macへの展開: relay task-048(2026-12-13依頼、Xcode CLTでビルド→~/.local/bin)。完了はinboxのResult参照。

- 会社Mac(d14461): 導入済み(task-048、2026-12-14)。onlineonly 0.1.3 は ~/.local/bin、オフライン化用バイナリは ~/.cache/dbx_hydrate_bin(初回に自動ビルド済み)。Dropbox直下は `~/dentsuDropbox Dropbox`。2026-12-14 に 辞書.txt で オフライン化→オンライン専用化 の往復テストOK。コマンドは個人Macと同じ(`dbx_offline.py [--list|--online] <パス>`)。
