# Salesforceレポート9本追加+DL前確認機能

## 2026-09-07T10:15:00+09:00
Status: done
What: ユーザー依頼で会社Mac(d14461)のSalesforce QBRパイプライン(`~/SalesforceExport/reports_pipeline/`)にレポート9本を追加(計17本、いずれも「_A/_B/_C」分割版)。加えて「ダウンロードが作業の邪魔になる」との要望に対応し、`download_all_reports.py`にダウンロード前のTeams自分宛て確認ステップ(`ask_before_download`)を追加: 確認メッセージ投稿→3分間返信をポーリング→返信あり/3分経過いずれかで自動的にダウンロード開始(返信内容によるキャンセルは未実装、あくまで事前アナウンス)。実機テストで17本全て成功、確認フロー(3分待ち→自動開始)も想定通り動作を確認済み。詳細は per-project memory `sf_reports_qbr_download_automation.md`。
Next: 個人Mac(ICPTokyo2022)側の`reports_pipeline_personal/reports_config.js`に同じ9本を追記する必要あり(このセッションからは編集不可、次回個人Macセッションで対応)。

## 2026-09-07T12:30:00+09:00
Status: done
What: ユーザーから、2026-09-06のメモリで「追加未実施」と記録されていた`00O7F00000Ayt1TUAR`（QBR集計用）月別_設定利益（仕掛）_v2.1について確認依頼があり、未反映だったことを確認。会社Mac`reports_config.py`に追加(計18本)し、単体ダウンロードで実機検証(正しいサブフォルダに保存確認)。
Next: 個人Mac側への反映対象が10本(先の9本+この1本)に増えた。次回個人Macセッションでまとめて反映すること。
