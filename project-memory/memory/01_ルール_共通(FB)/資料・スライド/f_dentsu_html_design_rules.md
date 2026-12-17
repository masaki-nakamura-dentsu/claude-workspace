---
name: f_dentsu_html_design_rules
description: 電通フォーマットのHTMLページはスキル dentsu-html に沿って作る。色・背景・書体はPPTテンプレV1の実測値、accentは線・点・数字のみ
metadata:
  type: feedback
---

HTML/Web/アーティファクトで資料を作るときは skill `dentsu-html`（`.claude-sync/skills/dentsu-html/`）を基本にする。見本: https://claude.ai/artifact/PsAw15gUrrj7DmdzDr9aDr（v2、本人が「とても良い」と承認 2026-11-18）。

**Why:** タグ社HTMLの「写真・図が多い／文字の強弱／文字と画像の比率」が良いとの評価。ただしv1で参照元の黒＋赤をそのまま移したところ「PPTの色と違う」と指摘され、PPTテンプレ実測に置換して承認された。
**How to apply:**
- 背景は grey縦グラデ(#BEC4CE→#A9AFBB)／off-white #E8E8E8／off-black #303030 の3種、文字は黒の太字、書体Verdana。
- accent #FE5021 はベタ塗りしない（線・点・強調数字・グラフの主役）。grey背景上に文字色で使わない。
- 色・書体は参照元ではなく、本人が基準にする元フォーマット(PPT実物)から実測する。確認は qlmanage で1枚ずつ描画。
- 関連: [[dentsu_pptx_template]]、[[f_visual_design_skill_and_sharepoint_page_write]]。
- skills/ はgit管理外（Dropbox同期）。他のMacでは `Scripts/install_skills.sh` でリンクする。
- 動き(2026-11-18追加): HTMLならではの動きを標準装備。数字カウントアップ・棒/折れ線/リングが描かれる・出現・視差・進捗線。`skills/dentsu-html/dentsu-html-motion.{css,js}` を埋め込むだけで既存部品に自動で効く。数字・グラフ・写真・図だけ動かし、1回だけ・1.6秒以内。動き低減/JS無し/印刷は完成形を表示。詳細は SKILL.md §5.5。
