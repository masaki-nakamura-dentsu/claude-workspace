---
name: f_visual_design_skill_and_sharepoint_page_write
description: デザイン原則は ~/.claude/skills/visual-design-principles にスキル化済み。SharePointモダンページの書き込み手順(checkout→MERGE→publish)と罠
metadata:
  type: feedback
---
2026-11-16 アレココ「設定運用関連」ページを刷新（入口カード3枚・セクション見出し+一言・主/副ボタン・KPIカード、PowerApps/Excel埋め込みは維持）。同時にデザイン知見をスキル `visual-design-principles` にまとめた（外でも使える）。

**Why:** 「デザインがイマイチ」を繰り返さない。文字サイズのメリハリ・色の役割・優先順位・他ページとの統一を毎回同じ基準で適用する。
**How to apply:** ページ/資料のデザインは先にこのスキルを読む。SharePoint書き込みは checkoutpage → items(ID) MERGE で CanvasContent1(HTML、外側を`<div>`で包む) → 下書きで画像確認 → publish。savepageはJSON専用、ValidateUpdateListItemは255字制限。元HTMLは退避済み: ~/.local/share/claude-playwright/settei_unyo_canvas_before_20261116.html。関連 [[f_pptx_type_scale_and_design_rules]] [[feedback_pptx_type_scale_and_design_rules]]
