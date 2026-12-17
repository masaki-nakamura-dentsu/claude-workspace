---
Status: done
---

# Smart-KINMU T列/V列プルダウン消失 対応 (2026-09-03)

小松さんから「T列(事業区分(AC))・V列(受益者区分(AC))のプルダウンが消えている」報告。原因は
[[gbc_smart_kinmu_automation]] で以前から予見していた既知の制限(openpyxl再保存でdata validation拡張が失われる)が2608分で実際に発生したもの。

## やったこと
1. 実ファイルで確認: `2608/202608_GBC_to cleansed.xlsx`(9/2に小松さんへ送信済)のFormatシートに
   `x14:dataValidations`(T12:T1500 → Code_210714update!$D$4:$D$42, V12:V1500 → Code_210714update!$F$4:$F$51)
   が存在せず、2607確定版(`_更新`)と比較して欠落を確認。
2. `_xlsx_recalc_fix.py`に`restore_format_dropdowns()`を追加し、`fix_and_recalc()`から自動実行するよう配線。
   workbook.xmlからFormatシートの実ファイル名を特定→x14:dataValidations extLstをxml注入で復元(冪等・欠落時のみ)。
   `make_gbc_cleansed.py`/`_infer_missing_juekisha.py`は両方とも`fix_and_recalc()`を呼んでいるので、今後の
   月次生成は自動的にこの不具合を回避する(コード修正はこれで完了、追加対応不要)。
3. 送信済みファイルの復旧版を`2608/202608_GBC_to cleansed_20260903.xlsx`として作成(標準の日付サフィックスルール適用、
   元ファイルは上書きせず保持)。extLst注入後、openpyxl再読込・zip整合性チェックで復元確認済み。
4. 小松さん宛て返信下書きをOutlook(クラシック版)に作成: 件名「2026年8月分 スマート勤務データ T列・V列プルダウンの件」、
   To: hitomi.komatsu@dentsu.co.jp / Cc: yamada.keita@dentsu.co.jp、添付は上記復旧版ファイル。原因短く説明し謝罪。
   **送信はしていない**(このプロジェクトの標準運用どおりdraftのみ作成、ユーザーが確認して送信)。

## 注意点(ユーザーへ)
- AppleScriptの`object of window`によるphantom判定が今回は誤検知(実際は正常なdraftなのにmissing valueを返した)。
  Outlook Web側の検索で実体・添付・本文とも正しいことを確認済み。この判定方法は今後あてにしないほうがよい。
- **同じ内容のdraftが2通(誤って2回作成)できてしまっている**。どちらも中身は同一・正常なので、どちらか1通を
  送信してもう1通は破棄してください(Claude側からのwindow close/削除操作は許可分類上ブロックされるため手動対応要)。
- 以前のセッションから残っている無関係の古いdraft3通(「(修正版)」「(推測なし・最終版)」等、件名「2026年8月分
  スマート勤務データ確認のお願い」系)も未整理のまま残っているので、まとめて破棄して問題ない。
