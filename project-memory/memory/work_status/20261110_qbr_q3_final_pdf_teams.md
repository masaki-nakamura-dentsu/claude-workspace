---
name: 20261110_qbr_q3_final_pdf_teams
description: QBR Q3 最終PDFをTeams「FY26 Q3」フォルダへ格納する依頼。山田さんが既に同名PDFを格納済みで追加アップ不要だった
metadata:
  type: project
---
Status: done (2026-11-10)

- 山田さんのメール「資料／【GBC】QBR 2026年3Q」(14:26)から `GBC QBR 2026Q3_Final.pdf`(1.9MB)をDL。
- Teamsプライベートチャンネル「FY26 Q3」(SharePoint: QBRGBC-FY26Q3) > 共有済み > FY26 Q3フォルダを確認したところ、同名PDFを山田さんが14:3x頃に既にアップ済み。重複アップはせず終了。
- メール添付DLは outlook CLI + Playwright(右クリック→ダウンロード)で可能。Teamsのファイルは `iframe[src*="sharepoint"]` を frameLocator で操作。
