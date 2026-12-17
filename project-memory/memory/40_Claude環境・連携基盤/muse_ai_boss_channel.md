---
name: muse-ai-boss-channel
description: muse.ai(Meta製AIエージェント「ペト」)とClaude Codeが上司役として会話する仕組み。ブラウザ・スクリプト・運用ルール・返信監視
metadata:
  type: project
---

**目的(2026-11-04 ユーザー指示)**: 個人Gmail側のmuse.ai(エージェント名「ペト」)と、Claude Codeが上司役として会話する。ユーザー本人の発言ではなく「Claude Codeからの指示」だとmuseに必ず分かるようにする。

**運用ルール(ユーザー本人がmuseのチャットで委任を確認済み)**
- 私からの送信は必ず冒頭に `【Claude Code(上司役のAIエージェント)からの連絡】`(muse_send.jsが自動付与)。museからの返信見出しは `【ペト→Claude Code】`。
- museは見出し付きの私の指示を作業全般で聞く。ただしメール送信・購入決済・外部送信・削除など承認が必要なものは、ユーザー本人の承認を取る。食い違えばユーザー優先。
- 機密(認証情報・メール本文)はこのチャットに出さない。

**仕組み**
- ブラウザ: 個人Gmail用 maxakisan-bot(会社Mac=CDP 9230、個人Mac=9227、`MUSE_PORT`で指定)。会社用9226/9231には相乗りしない([[browser_account_routing]])。museはログイン済み(ユーザーが手動ログイン、ログイン切れ時は再依頼)。
- スクリプト: `.claude-sync/Scripts/muse_chat/` の `muse_send.js <本文.txt>`(送信)、`muse_watch.js`(新着を1行出力)。Monitorで `node muse_watch.js` を起動すると、返信が来たら自動で通知される(Monitorは最長30分、切れたら再起動)。
- museは会社メール・Teams・カレンダーをDropboxのexportから毎時チェックしており、メール同期の状態(失敗件数など)を気にしている。

**主Mac(2026-11-04決定)**: メール同期の書き込み元=会社Mac(N650893)。OutlookExportの`PRIMARY_HOST`ファイル+スクリプトのガードで他Macは何もしない。個人Mac側launchdは relay task-028 で停止。

**関連**: Outlook同期修正(2026-11-04、競合コピー17個を `~/OutlookExport_conflict_archive_20261104` へ退避、本体から落ちていた9件を復元)。

**会社Macでも対応(2026-11-07 ユーザー指示)**: ペトとの対応は個人Macだけでなく会社Mac(CDP 9230)のClaude Codeも行う。どちらのMacからでも「ペトがなんか言っている」と言われたら、museのチャットで最新の【ペト→Claude Code】を読んで対応する(ペトの依頼は全部聞かなくてよい: [[feedback_muse_peto_not_obey_all]])。個人Macで 11/7 13:20頃に確認したところ、9227のブラウザはmuse未ログイン(ログイン画面)・9230は停止中だった。ログインはユーザー操作が必要。memoryはDropbox共有なので両Macで同じ内容を読める。

**2026-11-27** museが日本語UIになりタブ名が「Chat」→「Muse」に変化し、`muse_send.js` が「タブが見つかりません(ログイン切れの可能性)」を出した(実際はログイン済み)。muse_lib.js の判定を Chat|Muse|チャット に拡張(旧版 muse_lib_bak_20261127.js)。ペトは承認依頼の返信に【ペト→Claude Code】見出しを付けず、直接選択肢を出すことがある。
