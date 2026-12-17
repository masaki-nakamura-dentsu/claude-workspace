## 2026-11-15
Status: in_progress
What: AI会計士アシスタントの構築準備。設計書v0.1とロードマップ/未決事項を Work/AI会計士アシスタント/ に作成。memory ai_accountant_assistant_project 追加。
Next: 中村さんが未決事項(最初の1業務・ユーザー像・パイロット候補・事業形態・価格/原価・データ置き場)に回答→競合/ソース規約調査→~/dev/ai-accountant 骨格とEval雛形。

## 2026-11-15 (2)
Status: in_progress
What: ユーザー回答(監査系含む/知人会計士が協力・監修/個人事業/複数プラン/漏洩防止最優先/他士業展開)を反映。Webリサーチして 03_リサーチ結果 と 04_ヒアリング質問票 を作成。task-030(年末調整)完了を反映(inbox done、pending_reminders done)。
Next: 知人会計士へのヒアリング実施→最初の1業務を確定。並行して未確認事項(日税連/JICPA原文、ASBJ許諾、過去問年度ページ、e-Gov法令API商用条件、Anthropic ZDR vs Bedrock東京)を確認。

## 2026-11-15 (3)
Status: in_progress
What: 友人会計士向け構想説明PPTX(20枚・汎用テンプレ・過去の資料ルール適用)を作成して open。qlmanage分割でQA、validate通過、sectionLstなし。
Next: 中村さんの確認→修正(別名_01)→友人へ送付。ヒアリング日程調整。

## 2026-11-15 (4)
Status: in_progress
What: ユーザーが「友人が実際のプロトタイプを見たい。まずプロトタイプまで。会計士試験に合格できる水準に」と指示。構想説明PPTXは完成済み。プロトタイプ着手(コードは ~/dev/ai-accountant、Dropbox外)。
Next: 環境確認→法令取込(e-Gov)+出典付き回答アプリ+試験Eval(短答過去問)の最小版を作る。

## 2026-11-15 (5) プロトタイプ構築 途中経過
Status: in_progress
What: コードは ~/dev/ai-accountant (Dropbox外, git init済)。
- 完了: tools/parse_exam.py(金融庁の令和7年 第Ⅰ回r07a・第Ⅱ回r07b 短答式の問題PDF+正解PDFを構造化→data/exam/*.json。84問×2、満点 財務200/管理100/監査100/企業100、配点も取得済み。出典=公認会計士・監査審査会 PDL1.0で出典明記・加工表記が必要)
- 完了: aiacc/llm.py(LLMアダプタ。既定=`claude -p`、--setting-sources "" で個人設定を遮断。ANTHROPIC_API_KEYがあればAPI)、aiacc/exam_eval.py(並列採点・科目40%/総合70%判定)
- 実行中/済: `python3 -m aiacc.exam_eval data/exam/r07a.json data/exam/r07b.json --run base_sonnet_med --effort medium --jobs 8` (ログ runs_base_sonnet_med.log、結果 runs/base_sonnet_med/*.json)。企業法3問スモークは3/3正解
- 次: (1)ベースライン結果確認→低い科目(財務・管理の計算)をeffort high/Opus/自己検証で改善 (2)e-Gov法令API v2(https://laws.e-gov.go.jp/api/2/laws?law_title=...)で会社法・金商法・会計士法等を取り込みSQLite FTS5に格納し knowledge/retrieve.py(context_for)を作る→--rag評価 (3)app/server.py(標準ライブラリのみ)+app/static/index.html(案件ボード/チャット/根拠・承認の3ペイン) (4)README
- 注意: APIキー未設定。論文式は未対応(次フェーズ)。実顧客データは渡さない。

## 2026-11-15 (6)
Status: in_progress
What: プロトタイプv0完成(アプリ起動確認済み・競業取引の論点で20秒、条文10件の根拠つき回答)。短答ベースライン87%(合格基準72%)。RAG評価(企業法・監査論, run=rag_sonnet_med)をバックグラウンド実行中(結果は runs_rag_sonnet_med.log)。
Next: RAG結果で企業法・監査論の改善有無を確認→友人向けデモ手順の整理→論文式の評価設計(出題の趣旨・採点講評を使う)→API契約(ZDR)の方針をユーザーに確認。

## 2026-11-15 (7)
Status: in_progress
What: RAG評価完了(企業法100%/監査論75%)。デモサーバー(8765)起動中。コミット済み。
Next: 友人にデモ→フィードバック。監査基準等の取り込み、論文式評価、API契約方針の確認。

## 2026-11-15 (8) v1 UI刷新(ユーザーFB対応)
Status: in_progress
What: FB「クライアント別フォルダ/フォルダ内で自由に依頼/想定業務でやり取り/ファイル添付・メールそのまま/音声入力が動くように」に対応し ~/dev/ai-accountant を v1 に。クライアント→依頼(スレッド)→自由依頼、想定業務15種の叩き台(顧客対応/決算/監査/税務周辺/文書)、📎添付・ドラッグ&ドロップ・メール貼り付け/.eml(添付も分離保存)、xlsx/docx/pptx/pdf/画像OCR読取、非同期回答(ポーリング)、承認ゲート維持。音声=録音→端末内mlx-whisper(large-v3-turbo、.venv)を既定、ブラウザSpeech APIは選択式。
検証: say音声→webm→/api/transcribe、ブラウザ内にフェイクマイク注入のE2Eで入力欄まで確認。自由依頼(メール返信+請求書eml)は約80秒でファイル間の金額不整合まで指摘。実マイクでの確認は未(要ユーザー)。旧 data/app_state.json は未移行。
Next: 友人にデモ→想定業務の差し替え。実マイク確認。回答80秒は長い→effort/並列化/ストリーミング検討。

## 2026-11-15 (9) 出力デザイン刷新(ユーザーFB:文字ばかりで読めない)
Status: in_progress
What: AI回答をJSON構造(headline/level/kpis/chart/points/table/steps/draft/questions/assumptions/memo)で返させ、画面をレポートカード化。①結論を大見出し+信号色(ok/要確認/要対応)②KPIタイル③横棒グラフ(注目はオレンジ)④重要度順ポイント(色タグ)⑤表⑥次にやること(担当・期限)⑦メール下書きはプレーンテキスト+コピー⑧確認事項/仮定⑨詳細・計算過程は折りたたみ。量の上限をプロンプトで制限(points5/detail60字等)。JSON失敗時は従来Markdownにフォールバック。.msgのflex縮み不具合も修正。試算表レビューと返信下書きの2件で表示確認済み、コミット済み。
Next: 友人デモ後に色/項目を調整。写真は会計用途では不要と判断(必要なら顧客ロゴ等)。残: 実マイク確認、回答80秒の短縮。

## 2026-11-15 (10) 競合UI調査
Status: in_progress
What: Fieldguide/Basis/Digits/Karbon/CoCounsel/DataSnipper/MoneyForward/freee の公開ページを閲覧(タブは閉じた)。製品内画面が見えたのはFieldguideとDigitsのみ。学びを ~/dev/ai-accountant/docs/competitor_ui_notes.md に保存(コミット済み)。
Next: 取り入れ候補(計画→承認ボタン、次の一手ボタン、進捗表示、数字から原典へ)をユーザーに選んでもらい実装。

## 2026-11-15 (11) 競合ベース機能+独自優位 全部入れ 着手
Status: in_progress
What: ユーザー指示「競合がやっていることはベースとして全部、さらに我々の優位性を実装」。実装方針: (競合ベース)計画→承認、4段階進捗、次の一手ボタン、成果物パネル(編集/保存)、作業ログ、数字→原典ハイライト。(独自優位)サーバー側の機械検証=①根拠の引用文が原ファイルに実在するか照合 ②数式の機械検算 ③引用条文がDBに実在するか照合 ④読めていない/切り詰めたファイルの明示 → レポート上部に「信頼バー」(根拠7/7・検算3/3・条文2/2)。
Next: 実装→E2E確認→コミット。

## 2026-11-15 (12) v2 実装完了
Status: in_progress
What: 競合ベース機能+独自優位を実装しコミット済み(サーバー8765稼働中)。計画→承認(haiku約10秒)/4段階進捗/次の一手/成果物パネル(編集・保存・mailto)/作業ログ/原典ハイライト。独自=app/verify.py(根拠引用の原文照合・数式の再計算・条文実在照合・未読/切り詰め明示→信頼バー)。試算表レビューで根拠12/12・検算4/4・条文1/1。計画カード→実行→進捗→原典クリックまでE2E確認済み。
未確認: 返信メール依頼での下書き編集/保存/メールで開くの実機操作、「計画を修正」の反映、偽引用が赤表示される実例(単体テストでは検出)。
Next: 友人デモ。残課題=回答67秒の短縮、実マイク確認、複数ファイル90K字超の切り詰め表示、検証の精度(別表現の引用は partial 扱い)。

## 2026-11-15 (13) 実機確認+ダッシュボード
Status: in_progress
What: ユーザー指示「最初にアクセスしたらダッシュボードが右に出て、そこから会計士が仕事できる」。右ペイン先頭に「ダッシュボード」タブ(初期表示)を追加: 承認待ち/計画確認待ち/作業中/要対応の件数、各リスト(クリックで該当依頼へ)、会計士の「次にやること」、クライアント選択+想定業務ボタンで新規依頼、最近完了。コミット済み。
実機確認済み: 返信下書きの編集→永続化、フォルダ保存、件名抽出(mailto用)、「計画を修正」の指示が実行に反映(trail.note+回答が異常値に絞られた)。mailtoでメールソフトが実際に開くかは未(要ユーザー)。
Next: 友人デモ。残=偽引用が赤表示される実例、回答時間短縮、実マイク確認。

## 2026-11-15 (14) 偽引用ゼロ化+マイク診断
Status: in_progress
What: ユーザー「偽の引用は絶対にあってはいけない」「実マイクは未成功」「mailtoは起動OK」。①verify.py に problems()/finalize() 追加。引用は原文照合okのみ表示し、表示文もAIの文でなく原文の逐語切り出しに置換。不備があれば自動で1回AIに作り直させ、残った未照合引用は除去して信頼バーに「根拠を確認できず除去N件」を表示。実回答で12/12逐語一致を機械確認。②音声: 原因未特定。AudioContext停止時に「音が入っていません」と誤って文字起こしを止めるバグを修正し、診断ログ(data/miclog.txt、PUT /api/clientlog)を追加。サーバー側のwhisperはsay音声で動作(TTS音声で「減価償却費の計上漏れ」→「減価消費税の形状漏れ」と誤認識あり、精度課題)。
Next: ユーザーに実マイクで試してもらい data/miclog.txt で原因特定。精度はmodel切替(large-v3)も検討。

## 2026-11-16 UI/UX作り直し(v3)
Status: in_progress
What: ユーザー「プロのやり方を調べてUI/UXを作り直して」。調査(AI副操縦士のHITL/承認形骸化、Harveyの主張単位引用、Karbonのトリアージ、Linear/Superhumanの⌘K・J/K)→ docs/ux_research_and_redesign.md に方針と出典。app/static/index.html を再構築: ①右ペイン初期表示=「今日の仕事」(優先度キュー: 要対応→計画確認→承認待ち→作業中、J/K・Enter) ②回答カード=結論→裏取り1行→レビュー・ゲート→確認項目チェックリスト→次の一手(表/図/メモ/ログは折りたたみ) ③「要対応・注意」を1件ずつ確認しないと承認不可(UIとサーバー/api/approveの両方で強制、/api/reviewで保存) ④下書きは成果物タブに一本化 ⑤⌘Kパレット・/で依頼欄 ⑥中立配色・ダーク対応。旧版は git履歴(v2)。E2E確認済み(ゲート・永続化・承認→元に戻す・パレット・J/K・計画カード)。
Next: ユーザーの実画面フィードバック。未: 実マイク、狭い画面/ダークの目視、回答時間短縮。
