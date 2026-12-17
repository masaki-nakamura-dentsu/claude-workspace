# 2026-12-07 個人WindowsからNAS(ラズパイSamba)を使えるようにする
Status: done
- NAS=ラズパイ(192.168.0.16 / Tailscale 100.96.219.107)のSamba、ユーザー maxakisan。共有6つ(Photo_2026-のみrw)。
- Windows(DESKTOP-RYZEN5950)から445は LAN/Tailscale 両方到達OK。割当・保存資格情報は未設定だった。操作ユーザーは maxak(sshは maxakisan)。
- パスワードをログから取り出してWindowsへ送る操作はauto modeが拒否 → パスワード入力式の `C:\Users\Public\map_nas.ps1` を配置(パスワードは含まない)。
- 割当: Q=Photo_2026-, R=Photo_2022-2024, S=Photo_2021-2022, T=Photo_2019-2021, U=Photo_-2019, V=IO-Data_1TB(永続、cmdkeyで資格情報保存)。
- 注意: 過去ログ(Daily/ClaudeLog/2026/12/2026-12-05_個人Mac.md)にSambaパスワードが平文で残っている。
- 2026-12-07 本人がWindowsでmap_nas.ps1実行→Q:〜V:全接続を確認。初回は日本語入りでPS5.1が文字化け(引用符エラー)→ASCIIのみに修正。教訓: Windows PowerShell 5.1向け.ps1はBOMなしUTF-8だと日本語で壊れるのでASCIIにする。
- 2026-12-07 過去ログのSambaパスワードを伏せ字化(2026-12-05_個人Mac.md)。ラズパイに再接続されたPhoto_2024-2026(sda2, UUID 7038D80A38D7CD6A)をro mount+Samba共有追加(fstab/smb.confバックアップ *.bak_<日時>)、未マウントだったPhoto_-2019(sdh1)もマウント。Windows側のドライブ割当(W:)は未実施。
- 2026-12-07 W:(Photo_2024-2026)もWindowsで接続確認。Q:〜W:全7つ完了。Status: done
