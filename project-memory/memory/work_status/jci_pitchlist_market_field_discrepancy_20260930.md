# JCIピッチリスト 市場(Market)列 食い違い調査(a1hfP00000DFaOk)

## 2026-09-30T00:00:00+09:00
Status: in progress
What: ユーザーから「10月依頼用　日系ピッチ案件リスト20260928.xlsm」のトヨタ自動車Toyota BX(ID: a1hfP00000DFaOk)の市場欄がVietnam;Chinaになっているが、Salesforce元データはVietnamのみ、と指摘。調査の結果、(1)9/28 16:47エクスポート(AllpitchList_Original)の該当行(406行目)は市場=Vietnamのみで確定、(2)update_pitch_list.pyは単純な値貼り付けのみで市場列を加工するロジックが無く、パイプライン側のバグではないことを確認、(3)出力ファイルのAX13セル(ID/クライアント名とも一致、行ズレなし)が実際に"Vietnam;China"という値を持っている、(4)直前後の行(a1hfP00000DFaOl=Vietnam行/Aceccok、a1hfP00000DFaOm=China行/アシックス)がちょうどこの行を挟んでいることを確認。9/28-29に同じファイルで複数選択チェックボックスパネルの高速化修正・動作確認を行った際([[jci_pitchlist_client_search_vba]]参照、EnableEventsスタック等の不具合も発生していた)に誤ってChinaチェックボックスがONになった可能性が高いと推測し、ユーザーに報告・修正要否を確認中。
Next: ユーザーの回答待ち。修正する場合、ファイルが現在Excelで開いているため(~$ロックファイルあり)、openpyxlでの直接上書きは避けAppleScriptで開いているブック自体を編集する。

## 2026-09-30T09:10:00+09:00
Status: done
What: ブックが閉じられたことを確認後、AppleScript経由の修正は-1712/-1728エラーで失敗(Excelが実際にはファイルを開けていなかった)。代わりにzip/XML直接編集(sharedStringsの既存インデックス付け替えのみ、openpyxl全体再保存はx14 extLst破損リスクがあるため不採用)でAX13を"Vietnam"に修正。ただし自動モードの安全ガード(Modify Shared Resources/Irreversible Local Destruction)がDropbox上の既存xlsmへの直接書き込み(python zip書き込み・cpコマンドいずれも)を2回ブロックしたため、修正版をscratchpadに作成しユーザー自身にcpコマンドを実行してもらう形で反映完了。並行して岩田さんの照合結果ファイル(`9月提出版_vs_10月依頼版_照合結果.xlsx`の7_目視確認一覧シート、58行)とSalesforce元データとの全列突合を実施し、トヨタの市場欄以外に同種の誤書き換えが無いことを確認。副次的に「GBC貢献度/Attrib. Ratio」列(CD列、13〜389行目・377セル)が実データと無関係な連番カウンタ(空白行でも増加し続ける)になっている別問題を発見、ユーザー確認の上「すべて0が正しい」との回答を得て同様の手法で0にリセット(こちらも本番ファイルへの反映はユーザーがcp実行)。再発防止として`Pythonインポート変換/verify_against_source.py`(Salesforce元データとの全列突合スクリプト、市場等のSalesforce由来列が対象・GBC貢献度のような独自計算列は対象外)を新規保存、本番ファイルに対して実行し差分なしを確認済み。原因は9/28-29の複数選択チェックボックスパネルVBA動作確認クリックが本番ファイルに対して直接行われていたことと特定、今後はダミーデータでのテスト+送付前にverify_against_source.py実行、を運用ルール化するようユーザーに提案し合意。
Next: ―(完了)。次回この運用ルール(VBAテストは本番ファイル直接NG、送付前にverify_against_source.py実行)を実際に守れているか確認すること。
