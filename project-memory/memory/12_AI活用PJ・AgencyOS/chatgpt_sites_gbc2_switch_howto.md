---
name: chatgpt_sites_gbc2_switch_howto
description: 会社Mac共有ブラウザ9226でChatGPTをGBC２(Business)に切り替えてSitesを差し替える手順と、電通へ戻す手順
metadata:
  type: feedback
---
資料翻訳ツールのSites(全社版=電通WS / GBC２版)をv0.x.yへ差し替えるときは、本人に頼まず自分で行う(本人指示 2026-12-09)。

**GBC２への切替(9226, d.co.jp)**: UIの切替だけだと電通に戻る。`_account` クッキーが2つ(.chatgpt.com=電通 a1045b7f / host-only=GBC２ 9aa11b5c)あるため。手順:
1. 両クッキーをJSONに退避。
2. `.chatgpt.com` の `_account` を host-only(GBC２)の値に上書きし、host-only側もGBC２値で add_cookies し直す(host-onlyが電通値になっていると効かない。退避JSONは scratchpad ではなく memory に残す) → chatgpt.com を開き直すと「Dentsu Inc. GBC２ / Business」になる。
3. `/space?tab=suggested&artifact=sites` → サイト「資料翻訳ツール」を開く → 右下フローティングチャット(サイト作成公開)。
4. 添付は `[data-floating-chat-surface] input[type=file]:not([accept])` に set_input_files(メニュー経由は不可)。チップ表示とプロンプト入力を確認して `aria-label=送信`。約3分。応答のsha256がローカルと一致を確認。
5. 戻す: `.chatgpt.com` クッキーを退避値(電通)に戻し、プロフィールメニュー→ワークスペース名→「電通」を選んで開き直し、メニューが「電通 Enterprise」になるのを確認。作業用タブは window.name で識別して閉じる。
全社版は切替不要(電通WS、サイト名「資料翻訳ツール v0.9」)。

**注意**: ChatGPTの `/backend-api` をアクセストークンで直接叩くのは自動モードに拒否された。画面操作で行う。作業中は9226の他自動処理(平日朝のSFパイプライン等)と衝突しないよう短時間で。
関連: [[browser_account_routing]] [[pdf_translation_tool_project]]

2026-12-17追記: GBC２の _account 値(全桁)=9aa11b5c-9f43-4e66-b4e7-51dcbd43938d。2つのクッキーが両方とも電通値のことがあるので、両方にこの値を書いて切り替え、戻すときは切替前の値を両方へ。全社版でTLS証明書エラー(self-signed certificate)が出て差し替え不可の日あり(GBC２は成功)。時間をおいて再実行。
