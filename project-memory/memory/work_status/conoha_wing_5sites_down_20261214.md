---
name: conoha-wing-5sites-down-20261214
description: 2026-12-13夜からConoHa WING上の5サイト(個人ページ/管理サイト)が全ポート応答なし。切り分け結果と次の手
metadata:
  type: project
---
Status: open (ConoHa管理画面の確認待ち)

- Appmill(監視)が 2026-12-13 04:25 UTC(13:25 JST)に awit.world / mfk-photos.com / masakinakamura.com / kataribe.art / stellamarie.jp を同時に障害判定(応答コード0=接続不可)。
- 2026-12-14 時点: 5サイトとも DNS は 118.27.122.184(ConoHa WING)を返すが、22/80/443すべてタイムアウト。Google等は正常=手元回線ではない。
- rakugo-music.com は別ホスト(Cloudflare/Wix系)で正常 → 影響は ConoHa WING 契約(conoha@appare45.com、wordpress-main)に限定。
- ConoHa公式の12/13障害情報は検索で確認できず。Gmailに ConoHa 通知なし(通知は conoha@appare45.com 宛の可能性)。9月に ConoHa WING 不正アクセス事案(426アカウント)の報道あり、関連有無は不明。
- 次: ConoHa管理画面で契約状態(停止/支払い/障害告知)確認 → 必要ならサポート問い合わせ。復旧後 Appmill で確認。
- 参考: Appmill 12/17 13:00〜18:00 全監視停止(メンテ)。

## 追記: ConoHaログイン試行(gmailブラウザ=9227)
- 9227は未ログイン。保存パスワードの自動入力はCDP経由では効かず(フォーカス+↓+Enterでも空)。ログイン画面のタブを前面に開いたまま、本人にフィールドをクリックして候補選択+ログインしてもらう段取り。ログイン後に私が契約状態/障害告知を確認。
- Chromeのパスワード保存ファイルをKeychainから復号する方法は使っていない(本人の明示許可がない限り行わない)。

## 追記 2026-12-14(ログイン後の確認結果)
- gmailブラウザ(9227)でConoHaログイン済み。manage.conoha.jp/Information の告知(12/14付)で原因判明: **ConoHa側の障害**。契約停止・支払い問題ではない。
- 内容: 12/12 19:50頃、ConoHaが管理する別のレンタルサーバーで第三者の不正アクセスを検知 → 12/13 13:20頃から**WING全サーバーを停止**して調査中。12/14 8:00時点で Webサイト表示/SSH・FTP/Webメール・phpMyAdmin/コントロールパネル操作が不可。メール送受信は12/13 19:00に再開、メールサーバーへの侵入痕跡なし。再開時期は未定、続報は同ページ(manage.conoha.jp/Information)。
- 当方でできる対処はなし(復旧待ち)。パスワード変更等の依頼メール/SMSは便乗詐欺に注意。
- 次: ConoHaの続報を確認(Information一覧)、復旧後に5サイト+rakugo-music.comを確認。
Status: open (ConoHa復旧待ち)

## 追記 2026-12-15 続報
- ConoHa公式(www.conoha.jp/wing/news/ 12/15付「不正アクセスのご報告とサービス再開のご案内」): **12/15(火)夕方以降、順次再開**。再開時期はお客様ごとにメール案内(conoha@appare45.com宛)。
- 再開は新規構築環境へ、不正検知(12/12 19:50)より前の最新バックアップから復元 → **12/12 19:50以降のサイト更新は消えている可能性**。再開後にサイトを確認し必要なら再反映。
- 個人情報漏えいは未確認、メールサーバー侵入痕跡なし。侵入経路・WINGサーバー上データへのアクセス有無は調査中。
- 12/15朝時点で masakinakamura.com / mfk-photos.com は curl 接続不可(未復旧)。9227のConoHaログインは切れていた。
- 次: 夕方以降に5サイト疎通確認 → WordPress表示/12/12以降の更新有無/SSL証明書確認。
Status: open (復旧待ち)
