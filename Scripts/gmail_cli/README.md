# gmail_cli
個人Gmail(maxakisan@gmail.com)をIMAPで読む読む/下書きを作るCLI(送信はしない)。ブラウザ不要。
- 認証: アプリパスワードをキーチェーンに保存(`security add-generic-password -a maxakisan@gmail.com -s gmail-imap-app -w`)。
- `search "Gmail検索式" [--limit N]` / `read UID` / `recent [--days N]`。検索は \All 属性のフォルダ(日本語UIでは名前が違う。`[Gmail]/All Mail` は別物)。
- 日本語の検索語はIMAPリテラルで送る(引用符内の生UTF-8はGmailが拒否)。
- 個人Macで動作確認済み(2026-11-03)。他のMacではキーチェーン登録が必要。
- `attach UID [--out DIR]`: 添付を保存(既定 ~/Downloads/gmail_attach_UID)。
- `draft --body-file F [--to A] [--cc A] [--subject S] [--reply-uid UID] [--attach F ...]`: 下書きを作る(送信は本人がGmailで行う)。`--reply-uid` で宛先・件名・In-Reply-To/Referencesを自動設定し、スレッドに入る。下書きフォルダは \Drafts 属性で探す(日本語UIで名前が違うため)。
- 会社Mac: 2026-11-04 に登録・動作確認済み(アプリパスワード claude-gmail-cli-company)。draft/attach は 2026-11-17 追加(個人Macで動作確認、会社Macは未確認)。
