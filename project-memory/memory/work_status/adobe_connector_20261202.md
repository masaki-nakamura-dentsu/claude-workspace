# Adobeコネクタ(claude.ai経由)接続確認

## 2026-12-02T07:40:00+09:00
Status: done
What: 個人Macでclaude.ai経由のAdobeコネクタ(adobe-creativity.adobe.io/mcp)が見えることを確認。get_account_type=auth(フルのサインイン済み、ゲストではない)。使えるツール群: Acrobat/PDF(作成・変換・結合・分割・圧縮・OCR・墨消し・ハイライト)、画像(背景削除・被写体選択・補正・プリセット・生成拡張・ベクター化)、動画音声(クイックカット・リサイズ・音声強調・要約)、InDesign(データマージ・PDF→INDD・IDML)、Express(テンプレ検索・文字差替・HTML→Express)、Firefly Boards、Stock検索・ライセンス、フォント検索。Lightroomは検索のみで現像ツールなし、Premiere専用ツールなし。処理系はローカルパス不可(asset_add_fileかアップロード経由)。運用は[[mcp_on_demand]]のとおり「Adobe作業のときだけtrue、終わったらfalseに戻す」(今回true)。work_statusに従来のAdobe CLI記録([[adobe_cli_d14461_verification]])はあるが、コネクタ側の記録はこれが初。
Next: Adobe作業が終わったら ENABLE_CLAUDEAI_MCP_SERVERS を false に戻す。
