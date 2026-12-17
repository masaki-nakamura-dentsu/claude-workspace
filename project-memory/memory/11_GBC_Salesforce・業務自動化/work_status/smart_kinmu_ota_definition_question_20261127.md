---
name: smart-kinmu-ota-definition-question-20261127
description: 太田さんの11/26質問(Successful Input定義・作業領域の担当)への回答案と、BCチェックでDJ/DJN表記ずれがある発見
metadata:
  type: project
---
Status: open（2026-11-27 回答案を提示、未送信。作業領域ルールの担当者は記録で特定できず本人確認待ち）

- Successful Input % = BC入力チェック=1の作業時間 ÷ 全作業時間（Tableau `Smart_KINMU(GBC)_v2.32.twbx`の計算式）。BC=整形前の登録内容で事業区分・受益者区分が両方有効。
- 2026年10月は21.1%（GBC_clensed_2610.csv）。
- `Code_210714update` F列は「DJN -（株）電通（GBC）」だが実データは「DJ -（株）電通（GBC）」→一致せず未成功扱い（10月の作業時間の約21%）。「選択しない」は約26%。マスタは未修正（直すかは本人判断。過去月との比較に影響）。

関連: [[gbc-smart-kinmu-automation]]

## 2026-11-27 追記
- 用語集を作成: OneDrive/GBC戦略企画部_Smart-KINMU/Smart-KINMU_用語集_20261127.xlsx（2シート）。返信は添付する形に変更、未送信。
- 発見: TableauのNew Core Business計算式は半角「BX/ビジネスデザイン」で、データは全角「ＢＸ／ビジネスデザイン」→BXが未集計（2026年CSVの作業時間でBX 5.1%、集計されている分は約2.4%）。ワークブックは未修正（本人判断待ち）。
- 受益者大分類は主ダッシュボードが8分類（別名定義）。4分類版はQ1用シートのみ。
- 2026-11-27 10:29 本人が太田さんへ返信を送信(用語集添付)。作業領域の取り決めは最初は山田桂太さん、今は主導者未定と思う、と回答。打ち合わせには同席を申し出。残り: New Core計算式を直すかのみ。文体は [[nakamura-mail-style]] に反映。
