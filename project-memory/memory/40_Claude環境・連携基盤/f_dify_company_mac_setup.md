---
name: f_dify_company_mac_setup
description: 会社MacでもDify Sonnetをdify_llm.pyで使える(2026-11-26)。テキスト評価は最初からDifyへ。ログイン画面は別ウィンドウの理由を先に伝える
metadata:
  type: feedback
---
2026-11-26: 会社Macの `~/.config/dify_llm/sonnet.key` は本人がキーを渡してくれて設置(haiku/geminiは未設置)。キーはマシンごと(Dropbox外)。会社Macの証明書エラーは dify_llm.py がcurlに切り替えて回避する。

**指摘**: 大量テキストの評価はDify Sonnetを最初から使う。キーが無いときは画面操作で粘らず「キーを渡してもらえば使える」とすぐ聞く。
**指摘**: 別ウィンドウで出したログイン画面は「いつものブラウザではない」と受け取られた。9226であることとアカウントを先に伝える。
**How to apply**: 画像しか無い資料は、Mac内蔵Vision OCR(swiftc)で文字にしてからDifyへ渡すとトークンをほぼ使わない。関連 [[dify_llm_backend]] [[browser_account_routing]]
