# 利益スプリットアプリ: 受発注ヘッダNo重複による上書きバグ(H10-2608042240)

## 2026-09-11T(調査時)
Status: in progress
What: ユーザーから「同じ受発注ヘッダNoが月をまたいで再利用され、9月の登録で8月分が上書きされた」と報告。GBC利益スプリット管理表.xlsx(Requestsシート)とOutlook/Teamsログを突合し原因確認。2026-09-11 01:51にNaoki Fujiiが依頼月=8月/元金額2,039,355円(SP2→AP2)を「更新登録」、01:53に依頼月=9月/元金額-1,416,249円(SP2→AP2)を「更新登録」(いずれもPower Apps自動送信メールで確認)。しかしRequestsテーブルには9月分の1行しか残っておらず、8月分の行が消失している。根本原因は登録ボタンのマッチングロジックが受発注ヘッダNoのみで既存行を検索・上書きしており、依頼月を区別していないため([[profit_split_app_admin_cc_bug_fixed]]と同じアプリ、同じ「登録」ボタン系統の別バグ)。
Next: ユーザーに(1)8月分行の直接復元をExcelに行ってよいか、(2)Power Apps Studioの登録ボタンOnSelect数式(受発注ヘッダNo+依頼月の複合キーへの修正)をどう進めるか、を確認中。Studio編集はaiconアカウント権限が必要でClaudeの共有ブラウザでは編集モードに入れない制約([[feedback_powerautomate_aicon_browser_manual_only]])。

## 2026-09-11T(復旧実施)
Status: in progress
What: ユーザー承認を得て、消えた8月分の行(H10-2608042240、SP2部→AP2部 2,039,355円、ステータス"更新"、01:51メール本文どおりの備考、登録者Naoki Fujii)をopenpyxlで直接復元。編集前に`memory/backups/profit_split_20260911/`へバックアップ保存済み。Requestsテーブル(SplitRequests)範囲をA1:S11→A1:S12に拡張、日付・金額の書式は既存行からコピーして整合。詳細は[[profit_split_app_headerno_month_collision_bug]]に記録。ユーザーはPower Apps StudioのOnSelect数式恒久修正について「aiconでStudioを開き現在の数式をコピペしてくれれば(受発注ヘッダNo+依頼月の複合キーへの)修正版を返す」方式を選択。
Next: ユーザーからのOnSelect数式のコピペ待ち。受領後、複合キー版の修正数式を提示する。

## 2026-09-11T(修正数式提示)
Status: in progress
What: ユーザーが「登録」ボタンのOnSelect数式全文を貼付。2箇所の`LookUp(SplitRequests, Trim('受発注ヘッダNo') = Trim(txtHeaderNo.Text))`(新規/更新判定用と、Patch対象レコード特定用)を`&& '依頼月' = ddRequestMonth.Selected.Value`を追加した複合キー版に修正し、全文をユーザーに提示済み(他の箇所は無変更)。
Next: ユーザーがPower Apps Studioに貼り替え・保存・公開するのを待つ。完了後、同一ヘッダNo・別依頼月での新規登録テストで動作確認を行う。

## 2026-09-11T(公開完了・ダミーテスト提案)
Status: in progress
What: ユーザーが数式を保存・公開完了と報告。実データで検証すると管理者・部署宛に本物のメールが飛ぶため、ダミー受発注ヘッダNo(`TEST-0911`)で依頼月違い2回登録→Excel側で2行とも残るか確認する検証方法を提案。
Next: ユーザーのテスト実施待ち。

## 2026-09-11T(CAS Raw YTD側への反映)
Status: done(このタスク分は完了)
What: ユーザーから「CAS売総をまとめた(利益スプリット後)の各部へ配布しているExcelも更新して」と依頼。復元済みのRequests行(依頼月=8月、H10-2608042240、SP2部→AP2部 2,039,355円)を[[cas_profit_split_H10-2601045674_20260907]]と同じ手順でfile1(`GBC CAS実績_FY22 TO DATE.xlsx`のRaw YTD、6114行目0化+6116行目新規追加)・file2(`CAS集計 FY26_GBC_クライアント_件名別_final20260911.xlsx`を新規dated fileとして作成、Raw YTD 1228行目0化+1230行目新規追加)に反映。file1は`_xlsx_recalc_fix.fix_and_recalc()`で数式キャッシュ再計算済み。バックアップはArchive - Data for Tableau/20260911/に保存済み。9月分(-1,416,249円)は9月分CAS確定時(例年10月頭)に自動パイプラインが受発注ヘッダNo+依頼月の複合マッチで自動反映する見込みのため、今回は手動対応不要と判断。詳細は[[profit_split_app_headerno_month_collision_bug]]に記録。
Next: なし(このタスク分は完了)。Power Appsアプリの恒久修正の動作確認(ダミーテスト)は別途継続中。

## 2026-09-11T(セッション終了)
Status: in progress
What: ユーザーからtask end宣言。本セッションでの対応(データ復元・OnSelect数式修正・CAS Raw YTD反映)はすべて完了済みだが、修正後のダミーヘッダNo(`TEST-0911`)での動作確認テストは未実施のまま。
Next: 次回セッションで、ユーザーがダミーテストを実施済みか確認し、未実施なら再度促す。実施済みならExcel側で2行とも残っているか確認する。

