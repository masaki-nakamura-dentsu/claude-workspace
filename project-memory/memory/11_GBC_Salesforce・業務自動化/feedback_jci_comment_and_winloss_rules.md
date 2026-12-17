---
name: feedback_jci_comment_and_winloss_rules
description: JCI日系ピッチリストのコメント運用(2026-11-25ユーザー修正から判明)と、勝因敗因の自動判定時は拠点コメント原文を自由記入欄にそのまま残すルール、Excel残カウント式の修正
metadata:
  type: feedback
---
- **勝因敗因を自動判定(選択肢へ解釈)した場合も、拠点・BD部の原文コメントは必ず「その他/Others(自由記入)」(BU列)にそのまま(加工・接頭辞なし)入れる。** 選択肢名を原文の代わりに書かない。既存の自由記入があれば改行して原文を足す。**Why:** 11/25提出版でDANAMON・Yamaha BWのBUに選択肢名を入れてしまい、コメントの「原文は自由記入欄に残しました」と食い違った(ユーザー指摘)。 **How to apply:** 11月提出版の2件(a1hfP00000HLoT3, a1hfP00000JUVRo)のSF修正CSVは output/親案件_自由記入欄修正_20261125_11月.csv に準備済みだが、startがauto modeに拒否され未実行。
- **SFダウンロードで判明したユーザー修正の傾向(46件突合)**: 戦略企画部コメントは古い月(10/22等)の分を、対応済みなら消して今月(11/25)の分だけ残す。過去コメントの「〜してください」型の依頼文は解決済みなら削除。ユーザー自身が足す依頼は日付先頭で「11/25 勝因敗因を入れて下さい。」のように簡潔。解釈の追記は同じコメントに足す(例: 提供サービスに「Solution Planning」「Media関連全部」、敗因は「チーミングにもチェック」)。ピッチ・スコープの解釈: Toyota Dealers Conference=Brand - Corporate(自分はSales Promotionとしていた)、Kirin NPD調査=Brand - Product/Service(自分はOthers)。ディーラー大会/イベントでも案件内容次第でBrandを優先、Others/Sales Promotionは最後の手段。
- **Excel(依頼用フォーマット)の残カウント**: AD列(勝因その他=自由記入が空なら-1)は自由記入欄が「確認中」でも-1にする(以前は空のみ→Nintendo Lifestyle(Indonesia)が残0になった)。Format/日系ピッチ案件リストフォーマット依頼ver20261125.xlsm で修正済み(sheet1/sheet3のAD全行)。
- **Excelを自動操作するスクリプトの作業用ファイルはDropbox内に置く**(システムの /private/var/folders/.../T/ だとExcelが毎回フォルダアクセス許可を求める)。update_pitch_list.py は `_work_tmp/`(毎月フォルダ直下)を使うよう修正済み(2026-11-25)。他のExcel/AppleScript自動化も同様に。
- 依頼リストから外した案件がSFの残存で毎月復活する問題は、update_pitch_list.py の EXCLUDE_IDS に案件IDを足して除外(a1hGA00000A0Qd1 追加済み)。
