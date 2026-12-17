---
name: japan_singapore_assoc_https_consult
description: 日本シンガポール協会Webサイトのhttps化・セキュリティ相談(2026-12-10受領)の調査結果と協会への質問状況
metadata:
  type: project
---

# 日本シンガポール協会 サイトhttps化相談

依頼: 協会のWebサイト(http://www.singaaso.or.jp/)のセキュリティ対策を専門家に頼めないか、と相談を受けた。まずはhttpをhttpsにしたい。対応可否の判断材料として、協会へヒアリング中(2026-12-10に質問送付済み、返答待ち)。

## 調査結果(2026-12-10)
- DNS: www は origin.singaaso.or.jp のCNAME。IPは 180.55.189.124(逆引きは回線事業者系の汎用名で、レンタルサーバーではなく固定IPの自前サーバーの可能性)。
- NSは technowave(name.technowave.ad.jp / ns.technowave.ne.jp)。MX/SPFは aams6.jp 系の外部メール。
- 会社Macからは80/443ともタイムアウト(遮断か接続元制限)。本人のChromeでは http で表示でき、「保護されていない通信」表示=証明書なし。
- 保存HTML(~/Downloads/一般社団法人　日本シンガポール協会.html)の解析: WordPress等のCMSではなく手書きの静的HTML(jQuery+CSS)。トップだけで `http://www.singaaso.or.jp/…` の絶対URLが53件。外部連携は Facebookプラグイン、Blogger(jct-sg.blogspot.jp)、formzu(外部フォーム)。自前フォーム・DB・決済なし。

## 見立て
- 作業自体は軽い(証明書導入、http→https転送、全ページのリンク置換、動作確認)。
- 決め手はサーバーの管理者と権限(テクノウェーブがホスティングも担うのか、協会側の自前か)、FTP等の更新手段を誰が持つか。

## 協会へ質問した内容(返答待ち)
1. サイト更新の担当者と更新方法(FTP等)
2. サーバーの契約先・内容、テクノウェーブとの契約範囲
3. 同ドメインのメール利用の有無
4. 作業中の一時停止の許容と希望時期

**Why:** 引き受け可否は「サーバー管理者の特定と協力」で決まるため。
**How to apply:** 返答が来たら、サーバー管理者と権限の有無で対応可否を判断し、作業前にバックアップ取得と責任範囲(現状有姿)を明確にして受ける。
