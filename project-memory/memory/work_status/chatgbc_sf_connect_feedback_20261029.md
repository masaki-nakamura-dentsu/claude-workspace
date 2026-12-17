# ChatGBC「Salesforceに接続できない」フィードバックの原因調査

## 2026-10-29
Status: in_progress
What: ユーザー報告(スクショ: サウジ案件をSalesforceから抽出したい→「直接接続は確認できていません」)。原因=仕様。ChatGBC(ChatGPT Skill)はSalesforceライブ接続を持たず、同梱パック(cases_*.md、2026-09-30時点スナップショット、サウジ関連は約50行ヒット)のみ検索する設計。SKILL_20261029_05 の Retrieval rule 2/7 でコネクタ・SF live検索を禁止。共有チャット(chatgpt.com/share/e/...)は未閲覧(9224停止中)ため、Skillが有効だったか・「Salesforce」1語の入力だったかは未確認。
Next: 共有チャット確認→「Salesforceから抽出」依頼時の応答文をSkillに追加するか本人判断。

## 2026-10-29 続き(共有チャット確認)
Status: in_progress
What: 共有チャット(9226のchatgpt.comタブ)を読んだ。「@chatgbc」で起動→定型の挨拶(Skill指示文に無い文言)→「サウジ関連の事例」にSkillの規定(メニュー/cases_*.md/URL表)に沿わず、Teams検索(コネクタ)で回答し「Salesforceは検索対象外」と明記→次の「Salesforce」1語で「直接接続できていません」。思考量Instant。ユーザー方針: SF live接続は無いが、同梱データから検索結果を出し、「○月時点のデータ。最新はSalesforceで」と誘導するのが正しい挙動。
Next: ①指示文に「Salesforce」「SFから抽出」等への応答ルール(パック検索→時点明記→SF誘導)とTeams検索で代替しない旨を追加 ②@chatgbc起動でSkill本文が効いているかの検証(Thinking/Instant比較) ③push(ChatGPT/Dify)は本人確認後。

## 2026-10-30
Status: in_progress
What: 下書き作成。GPT作業/SKILL_20261030.md と SKILL_Dify_for_paste_20261030.md(それぞれ 20261029_05 / Dify_20261029_02 に Always-on #9「Salesforce抽出依頼」を追加)。内容=SF/案件抽出系の依頼はパックのcases_*.mdで検索し表を出す・「接続できない」と言わない・Teams等コネクタで代替しない・「2026年10月19日時点(パックのSF書出し日=knowledge_index.db更新10/19)。最新はSalesforceで」を必ず明記。裸の「Salesforce」は国/クライアントを1行で聞く。日付は月次更新(11/2以降)のたびに更新が必要(未自動化)。
Next: 本人が下書き確認→ChatGPT Skill(CDP_PORT=9226でchatgpt_skill.js push)とDify反映→@chatgbcでInstant/Thinking比較テスト。

## 2026-10-30(続き)
Status: done(実走検証のみ残り)
What: SKILL_20261030をChatGPT Skillへ反映(v218、指示文一致、アイコン維持)。Difyへ下書き反映→テスト(サウジSalesforce案件7件、時点文付き)→公開。月次ジョブ monthly_update_company.sh に sync_sf_date を追加(tools/sf_date_sync.py、単体テストOK、bash -n OK)。
Next: 11月初回の月次実走でSF日付更新が動くか確認。@chatgbc で Instant/Thinking の実機テストは本人側。

## 2026-10-30(続き2)
Status: in_progress
What: 中村さん指示で(1)SF更新を週次化: weekly_salesforce_update.sh + install_weekly_salesforce.sh を作成、実走中(--force, CHATGPT_PORT=9226)。(2)事例検索はSFだけにせずアレココ・dentsudot・LoveTheWorkを優先(以前からの方針)→Always-on #9を見出し固定(①アレココ②dentsudot③LTW④SF)に改訂、SKILL_20261030_02をSkill v222に、Dify_20261030_02を公開。Difyテストで①〜④の順に出ることを確認(アレココはサウジ広告事情1件、dentsudotは該当なし、LTW5件)。
Next: 実走結果確認→install_weekly_salesforce.sh で launchd 登録。Dify出力で「アレコレ/アレココ」表記ゆれ(要確認)。

## 2026-10-30 10:05(週次ジョブ初回実走)
Status: in_progress
What: weekly_salesforce_update.sh --force の初回実走は「Salesforce書き出しに失敗」で停止(download_all_reports.py: 即時ダウンロードなし、かつ確認コード画面も見つからない)。DB・Skillは未変更(書き出しより前で止まったため)。Skill指示文(v222)とDify公開は反映済み。
Next: SF側のログイン/確認コード状態を確認→再実走→launchd登録。
再開時の一文: 「ChatGBCのSalesforce週次更新の続き。work_status/chatgbc_sf_connect_feedback_20261029 を読んで」

## 2026-10-30 10:30
Status: in_progress
What: 中村さん訂正「ソース指定時はそのソースのみ。アレココ等優先は通常出力時」→ #9を(A)指定=そのソースのみ/(B)指定なし=優先順 に改訂(_04)、Skill・Difyへ反映。週次SF書き出しの失敗を調査: レポート画面は開ける(14,922件)が、エクスポート確認後にDLもコード画面も出ない(原因未特定、~/Downloadsにも無し)。
Next: エクスポートのUIを実機で再現して原因確認(ダイアログ文言)→再実走→launchd登録。
再開時の一文: 「ChatGBCのSalesforce週次更新の続き。work_status/chatgbc_sf_connect_feedback_20261029 を読んで」

## 2026-10-30 10:30(エクスポート原因特定・修正)
Status: in_progress
What: 原因=全履歴レポート(1.5万行)はエクスポート確認クリックから約16秒後にDL開始、共通処理 download_one_report の expect_download が15秒で打ち切り→取りこぼし(本人確認画面も出ないので「見つかりません」)。~/Downloads にも落ちない(CDP接続ではPlaywright管理)ため救済も効かない。修正: ~/SalesforceExport/reports_pipeline/download_all_reports.py に定数 IMMEDIATE_DL_TIMEOUT_MS(既定15000=QBR用は不変)を追加、download_full_history.py で90秒に上書き。単体実走成功(salesforce_source/GBC全履歴_案件活動_20261030.xlsx 3.5MB)。バックアップ=scratchpad download_all_reports.py.bak。
Next: weekly_salesforce_update.sh --force(CHATGPT_PORT=9226)を再実走→DB入替/パック/Skill・Dify反映確認→install_weekly_salesforce.sh で launchd 登録。反映は本人確認後。
再開時の一文: 「ChatGBCのSalesforce週次更新の続き。work_status/chatgbc_sf_connect_feedback_20261029 を読んで」

## 2026-10-30 11:00(週次ジョブ再実走完了・launchd未登録)
Status: in_progress
What: weekly_salesforce_update.sh --force 再実走が最後まで成功(10:28 SF書出し→DB入替→パック再生成→ChatGPT Skill v227 7ファイル照合一致→Dify 7ファイル反映→指示文の日付「2026年10月30日時点」更新・公開)。行数: apac 24694→24616, global 19772→19615, japan 469→521 ほか。launchd登録(install_weekly_salesforce.sh)は自動モードの権限判定で拒否され未実行。今週分(W44)は実施済みマーク済。
Next: 本人が登録を許可するか自分で実行→来週の初回自動実走(11/2以降の平日9:40)でSF認証が通るか確認。@chatgbc の Instant/Thinking 実機テストは本人側。

## 2026-10-30 11:10(launchd登録完了)
Status: done
What: 本人の明示指示で install_weekly_salesforce.sh を実行。com.nakamura.agencyosweeklysalesforce を登録(plist検証OK、launchctl list に出現、平日9:40、今週W44は実施済みで次回は11/2以降)。
Next: 来週の初回自動実走でSF認証が通るか確認。

## 2026-10-30 13:40(朝のSFバックアップへ統合)
Status: in_progress
What: 中村さん提案で、ChatGBC用の全履歴レポートを毎朝9:00のQBR用パイプライン(sfreportspipeline、18本約85秒)の19本目に統合。reports_config.py に morning_only/dl_timeout_ms 付きで追加、download_all_reports.py は per-report の dl_timeout_ms と morning_only(12時前のみ)に対応(.bak_20261030あり)。download_full_history.py は今日のパイプライン取得分があればそれを使い(実行中なら最大15分待つ)、無ければ従来どおり自前取得。19本目単体の取得は成功(認証切れでAuthenticator承認が必要だった)。並列DL化は、18本で約85秒→約25秒の短縮にとどまり、過去に同時DLで0バイト事故(9/10)があるため未実施・提案のみ。
Next: 明朝(月曜11/2 9:00)のパイプラインに19本目が入り、9:40の週次ジョブが拾うか確認。週次ジョブの蓄積(3.5MB/日)の整理方針は本人判断。

## 2026-10-30 14:00(並列DL実装・オフライン化方針)
Status: in_progress
What: 中村さん指示「2秒ずらして並列DL」を実装。~/SalesforceExport/reports_pipeline/parallel_dl.py(asyncio、2秒ずらし、同時6本、別スレッドで実行)を新設し、download_all_reports.py の _run_pipeline に組み込み(1本目は従来処理で認証確認→成功なら残りを並列→失敗分は従来の1本ずつ処理へ。SF_PARALLEL=0で無効化。バックアップ .bak_20261030_02)。検証(別フォルダ・Teams通知なし): 18本 並列47秒 vs 逐次143秒、中身は逐次と同一(違いはレポート内の生成時刻セルのみ)。古いファイルは削除しない方針(本人指示)。オフライン化: Dropbox 277にCLI無し→本人選択で「Dropbox環境設定の自動オンライン専用」を採用(本人が1回設定)。
Next: 本人がDropbox設定を有効化→11/2(月)朝の9:00実走で並列(19本)と9:40週次ジョブを確認。
