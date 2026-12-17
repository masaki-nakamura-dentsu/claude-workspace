---
name: feedback_pdf_open_in_spread_view
description: 書籍・冊子のPDFは見開き(2ページ表示)で開く設定にして作る
metadata:
  type: feedback
---
本・冊子(喫茶去など)のPDFを作るときは、実際の本のイメージを確認できるよう、開いた時点で見開き表示になる設定にする。

**Why:** 本人が見開きでレイアウトを確認するため(2026-12-10 喫茶去2026で指示)。
**How to apply:** InDesign書き出し後に pikepdf で Root に PageLayout=/TwoPageRight、ViewerPreferences/Direction=/R2L(縦組み右開きの場合)、OpenAction=[page0 /Fit] を設定。左開きなら TwoPageRight+L2R。書き出しは単ページのままにし(spread書き出しにしない)、開き方だけ変える。[[work_status_protocol]]
