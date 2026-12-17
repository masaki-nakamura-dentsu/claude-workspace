# onlineonly 監査メモ(2026-12-13)
元: github.com/Zamua/onlineonly @26297d4 (v0.1.3, MIT)。差分は PATCH_vs_upstream_26297d4.diff。
- 不審点なし: system/exec/NSTask/ネットワーク/環境変数/ファイル書込なし。通信先はDropboxのFinder連携Machポートのみ。
- 改変: MCP機能をCLIビルドから除外 / -t の厳密検証 / Dropbox同期フォルダ外・ルート丸ごとを拒否(--allow-rootで解除) / error・ignored・locked状態のオンライン専用化を拒否。
- 検証: make build/tests で 151件OK、Piano/39117.pdf で online→offline 往復OK。
- ビルド: make onlineonly && install -m755 onlineonly ~/.local/bin/ (Xcode CLTが必要)
