---
name: feedback_pbi_source_check_before_refresh
description: 月初CAS更新後はPower BI更新を頼む前に pbi_source_check.py でローカル形式とSharePoint同期を確認する(10942エラー再発防止)
metadata:
  type: feedback
---

月初のCAS数字更新はスピード重要。2026-11-04、Power BIが DataFormat.Error 10942 で何度も失敗した。原因は2段: (1)9:06のfile1追記後にExcel再計算・保存が未完でopenpyxl形式のまま、(2)修復後もOneDrive同期が詰まりSharePoint側が壊れた版(v73, 10KB)のまま。ブラウザからの上書きは同期自身のロックで不可、ユーザーが手動アップロードして解決。

**Why:** ユーザーが「同じミスが起きないように」と指示。Power BIは yamada_keita のOneDrive(SharePoint)上のファイルを読むので、ローカルが正しくても同期が終わるまで失敗する。

**How to apply:**
- CAS月次更新(file1追記・Client Name・Crosstable)のあと、Power BI更新を案内する前に `python3 -W ignore ~/CASExport/pbi_source_check.py` を実行しOKを確認(最大15分同期待ち)。cas_monthly_pipeline.py には組込み済み(NGならTeams WARN)。
- 確認内容: ローカルのExcel保存済み/openpyxl痕跡なし + SharePoint REST(`sp_verify.js`、会社Mac 9226ブラウザ)のサイズがローカルと一致。
- 同期が詰まったらOneDriveの一時停止→再開、それでもだめならユーザーに手動アップロードを依頼(ロック中は自動不可)。
- 関連: [[openpyxl_empty_v_tag_corruption]], [[cas_csv_download_automation]]
