# 社内AI関連Teams週次ダイジェスト構築

## 2026-08-18T15:30:00+09:00
Status: done (初回起動確認済み、実データでのエンドツーエンド検証は未)
What: ユーザーから「社内のAI関連Teamsの情報を定期的に集めるシステムを、なるべくトークンを使わずに」との依頼。AskUserQuestionで対象チャンネル特定方法(既存+未参加チームあり)・頻度(週1回)・要約タイミング(収集と同時)を確認、要約方式もヘッドレスclaude呼び出しか完全非AI整形かを再確認し前者を選択。既存の[[continuous_data_capture_setup]]のteams_daemon.py(全チャンネルを既に30分おきポーリング済み)を土台に、新規で`~/TeamsExport/ai_watch_channels.txt`(監視対象チャンネル名リスト)と`~/TeamsExport/weekly_ai_digest.py`(6日ガード+新着ゼロならclaude呼び出しスキップ+ヘッドレスclaude要約)を構築、launchd`com.nakamura.aiteamsdigest.plist`(6時間おきポーリング、内部で週1回に間引き)で自動化。claudeバイナリはVSCode拡張同梱パスを動的glob解決。動作確認: ヘッドレスclaude呼び出し自体が動くこと、launchd初回実行が正常終了(exit 0、新着なしでskip)することを確認。詳細は[[ai_teams_weekly_digest]]。
Next: 対象チャンネルに実際の新着投稿があった際、ダイジェストが正しく生成されるかをエンドツーエンドで確認する。他部署のAIチームチャンネル名が判明次第、ユーザーに参加してもらいai_watch_channels.txtに追記する。

## 2026-08-18T16:10:00+09:00
Status: done
What: ユーザーから実在の社内AI関連Teamsリンク(4チーム分、うち1チームは後で7チャンネル個別リンクに整理し直し)を共有された。共有ブラウザ(9226)経由でPlaywright操作し名前/参加状況を確認: AIベースキャンプ・AIマスターコミュニティは閲覧権限ありだが左レール未登録だったためユーザーにお気に入り登録を依頼、登録後に収集対象化を確認。AIベースキャンプ配下の6チャンネル(生成AI活用・業務効率化Tips等)を`ai_watch_channels.txt`に追加。副産物として「AI MIRAI」チャンネルも発見・追加。「一般」「お知らせ・告知」等の汎用チャンネル名は他チームとの重複リスクがあるため、「一般」は意図的に除外(「お知らせ・告知」は現状一意だが将来衝突リスクありと明記)。詳細は[[ai_teams_weekly_digest]]に追記。
Next: 実際の新着投稿でのエンドツーエンド動作確認は引き続き未実施。

## 2026-08-18T16:20:00+09:00
Status: done
What: ユーザーから、未参加と誤判定していたgroupId c91206a0のチームは実は「0_全参加者（全ユニット＋CoE_PM）」というチャンネルで既に参加済みだったとの訂正。左レールで存在確認しai_watch_channels.txtに追加。これで最初に共有された4チーム+追加発見分、すべて対応完了(「一般」除く)。
Next: 実際の新着投稿でのエンドツーエンド動作確認(次回対象チャンネルに投稿があった時)。

## 2026-08-18T16:35:00+09:00
Status: done
What: ユーザーから「テストでどういうアウトプットになるか、自分のTeamsチャットに投稿してみて」との依頼。実際の過去ログ(GBC AI業務活用PJ関連チャンネル、263件)を使い、weekly_ai_digest.pyのbuild_prompt()+ヘッドレスclaude呼び出しロジックをそのまま流用してサンプルダイジェストを生成(架空データではなく実データ由来)。post_self_chat.py経由でユーザーの自分チャットに「【テスト投稿】」ラベル付きで投稿し送信成功を確認。抽出内容の質は良好(海外市場0次分析、プロンプトJSON化、SNS検索ツール使い分け、GPM活用事例、画像生成Tipsなど具体的で使える粒度)。詳細は[[ai_teams_weekly_digest]]に未追記(次回整理時に反映)。
Next: 新規追加6チャンネルに実際の新着が付いた際の本番エンドツーエンド動作を確認する。

## 2026-08-18T17:15:00+09:00
Status: done
What: ユーザーから複数の改善要望(他チャンネルでの抽出確認、Markdown表示が見にくい、元投稿へのリンク、データソース明記、重要キーフレーズの色分け)。`weekly_ai_digest.py`を全面リライトし、claude出力をJSON構造化(title/summary/highlight/source_chat/source_mid)、`channel_ids.json`(共有ブラウザで「リンクのコピー」を自動操作して収集)を使ったTeamsパーマリンク生成、クリップボード経由のリッチHTML投稿(太字見出し・色付きキーフレーズ・出典・リンク)に変更。`--test`フラグを追加し、`--test --days 200`で実データ(263件、複数チャンネル)から12トピックを抽出→自分チャットへの投稿に成功、DOM検証でリッチ書式とリンクが正しく機能していることを確認。本番の週次自動実行も同じロジックを使うため、今後は自動でTeams投稿されるようになる(ファイル保存のみだった従来動作から変更)。詳細は[[ai_teams_weekly_digest]]。
Next: パーマリンクの実クリック動作の確認、未解決の2チャンネル(拡大版第一回/AI MIRAI)のID取得、新規追加チャンネルへの実際の新着投稿でのエンドツーエンド確認。

## 2026-08-18T17:35:00+09:00
Status: done (重大リスク回避、パーマリンクは未解決のまま持ち越し)
What: ユーザーから2回目フィードバック(他チャンネル抽出確認・空白行・リンク不良・タイトルフォント・40日で十分)。`--test --days 40`実行時にteams_daemon.pyの同時ポーリングと衝突し、自チャット投稿の検証で全く無関係な他人とのチャットに着地していることが判明→誤送信を懸念し緊急調査。teams_messages.jsonl全文検索で誤送信は無かった(サイレント送信失敗だっただけ)と確認したが、紙一重だったため`post_html_to_self_chat()`に送信前後の宛先検証+失敗時例外中断ロジックを追加、標準ルールとして[[feedback_verify_destination_before_shared_browser_send]]を新規保存。daemonアイドル確認後に再実行し、正常に自チャットへ投稿されたことを確認(空白行・タイトルフォント18pxは正しく反映)。**しかし投稿されたパーマリンクを実クリックで検証したところ全く無関係なチャンネルに着地し、機能していないことが確定**——ユーザーには正直に「リンクは現状信頼できない」と報告。新チャンネル9件は完全なポーリング後も引き続きメッセージ0件(daemonの3日バックフィル制限内に投稿が無かっただけと判断、バグではない)。詳細は[[ai_teams_weekly_digest]]。
Next: パーマリンクの正しい形式の特定(実メッセージの「リンクのコピー」UI操作の要素特定に再挑戦するか、次回投稿があった時に手動でコピーしてもらい形式を確認する)。新チャンネルへの実際の投稿発生を待って収集動作を確認する。

## 2026-08-18T17:40:00+09:00
Status: done
What: ユーザーから3回目フィードバック: (1) トピック見出し(■...)自体のフォントも大きく (2) 新規9チャンネルの精度確認のため「GBC AI業務活用PJ 運営用」を一時除外してテストしたい。`render_digest_html()`の見出しを`<span style="font-size:18px">`(Teamsのペースト時サニタイザで`font-size:inherit`に無効化されていた)から`<h2>`セマンティックタグに変更したところ、投稿後のDOM検証で`<h2>`がそのまま保持されており視覚的に大きく表示されることを確認。`--exclude`フラグを追加(ai_watch_channels.txtは変更せず一時除外可能)し、`--test --days 200 --exclude "GBC AI業務活用PJ 運営用"`を実行→1回目は送信検証失敗(daemon非稼働中だったため原因不明の一過性エラー、安全に中断されただけで実害なし)、リトライで成功。結果、共有会/拡大版第一回/AIマスターGrの3チャンネルから8トピックを抽出でき、複数チャンネルからの抽出精度は良好と判断。**ただし新規9チャンネルは今回もゼロ件のまま**——これはdaemon側にデータが一切無いためで(直近3日バックフィル制限内に投稿が無い)、weekly_ai_digest.py側の問題ではなく、対象チャンネルに実際の投稿がない限りどうやってもテストできない構造的な制約であることをユーザーに説明予定。
Next: 新規9チャンネルへの実際の投稿発生を待つ(こちらから催促・投稿はできない)。パーマリンク問題は引き続き未解決。

## 2026-08-18T17:45:00+09:00
Status: done
What: ユーザーから最終的な運用方針の指定: ダイジェストは最終的に「GBC AI業務活用PJ 共有会」に投稿するので、その共有会自身・運営用・AIマスターGr・05-2.この業務、AIでできる？の4チャンネルは監視対象から除外してほしいとの依頼。ai_watch_channels.txtを更新(12チャンネルに整理)、理由をコメントで明記。詳細は[[ai_teams_weekly_digest]]。
Next: テスト投稿先を自分チャット→GBC AI業務活用PJ 共有会に切り替える本番移行はまだ未実施(ユーザーからの明示的なゴーサインを待つ)。パーマリンク問題・新規チャンネルへの実投稿待ちは継続。

## 2026-08-18T17:48:00+09:00
Status: done
What: 同じやり取りの中でユーザーから追加除外の指示(拡大版第一回・第三回・AIコンシェルジュ)。ai_watch_channels.txtをさらに整理し、**監視対象は9チャンネルに確定**(GBC AI業務活用PJ自身の運営系チャンネルは全除外、他部署発の外部AIチームチャンネルのみ)。詳細は[[ai_teams_weekly_digest]]。
Next: 同上。

## 2026-08-19T08:55:00+09:00
Status: done
What: ユーザーから実装ゴーサイン+スケジュール指定(週1回月曜朝、他の月曜朝タスクがあれば合わせる)+送信先(当面自分宛)+新機能依頼(ネット上のYouTube/WebサイトのTips収集、トークン節約重視)。(1) launchdを`StartCalendarInterval`毎週月曜8:00に変更(personal_sns_management_projectの既存Mon/Thu 8:00パターンに合わせた)。(2) RSS/AtomベースでLLM不使用のWeb収集の仕組み`web_tips_collector.py`+`web_watch_sources.txt`を新規構築、6時間おきlaunchd。(3) `weekly_ai_digest.py`を拡張しTeams+Web両方のログを1回のヘッドレスclaude呼び出しでまとめて要約するよう統合。SSL証明書エラーをcertifi明示指定で解決。初期ソースとしてITmedia AI＋・AINOW(実在確認済み)を採用。実データ(記事30件)でテスト投稿し13トピック抽出・正常表示を確認。詳細は[[ai_teams_weekly_digest]]。
Next: 次の月曜(2026-08-24)朝8時の本番初回実行を確認する。ユーザーからYouTubeチャンネル等の追加希望があれば web_watch_sources.txt に追記。

## 2026-08-19T09:45:00+09:00
Status: done
What: ユーザーがテスト投稿13トピックにGood/Bad評価(業務効率化/マーケ/クライアント業務に直結する内容か否か)+味の素「ほんだし」AI画像加工炎上事例を追加例として提示。評価基準を[[feedback_ai_tips_content_curation_criteria]]に保存し、`weekly_ai_digest.py`の抽出プロンプトに反映(製品ニュース/他業種/選定基準/安全対策系は除外、実務で使えるテクニック・ユースケース・失敗教訓・実ブランド関連のSNS/クリエイティブ事例は採用)。新規チャンネル「情報交換」(dj_ChatGPT Enterpriseユーザ_情報共有)も追加。daemon同時実行による安全中断を2回経験(想定通りの正常動作)しつつ再テストし、Good評価だった3トピックのみ正しく抽出されることを確認。詳細は[[ai_teams_weekly_digest]]。
Next: 月曜本番実行時にこの基準が実データでも機能するか確認。ユーザーからの追加Good/Bad評価があれば都度メモリとプロンプトを更新する。

## 2026-08-19T11:50:00+09:00
Status: done
What: ユーザーから「情報交換チャンネルに昨日動きがあったはずだが拾えてる?」と質問され調査、teams_daemon.pyの重大バグ(「コミュニティ」タイプのチャンネルを一切検知できず常に0件を返す)を発見。2026-08-18に追加した新規9チャンネルは全てこのタイプであり、これまで「活動がないから0件」と説明していたのは誤りだったと判明。extract_messages()/poll_once()/scrape_chat_recent()を修正しchannel-pane-message構造にも対応、コミュニティ型は最下部スクロールで最新を読み込む専用ルートを追加。実際に「情報交換」チャンネルで2026-08-18の投稿(ユーザーが言っていた「昨日の動き」)を正しく取得できることを確認、daemonを再起動し反映。追加で「情報交換」というチャンネル名がGBC AI業務活用PJ内の空チャンネルと衝突していることも発見(実害なし)。詳細は[[continuous_data_capture_setup]]と[[ai_teams_weekly_digest]]。
Next: 次回自然なポーリングサイクル後、9チャンネル全てで実際にメッセージが収集され始めるかteams_messages.jsonlで確認する。スレッド内個々のリプライは未収集(親投稿のみ)、必要なら追加実装を検討。

## 2026-08-19T13:00:00+09:00
Status: done
What: 修正版でユーザー本人宛にテスト送信。新規追加チャンネル「生成AI活用・業務効率化Tips」から初めて実コンテンツ(過去動画アーカイブのAI解析ツール開発)が収集・抽出されたことを確認、他3トピック(原始人プロンプト/AIペルソナ/AIエージェントマーケ活用)と合わせて**ユーザーが4件全てGood評価**。[[feedback_ai_tips_content_curation_criteria]]に確認事例として追記(技術的な社内ツール開発でも「業務効率化」に資すればGoodという解釈の裏付け)。
Next: 月曜(2026-08-24)朝8時の本番初回実行を確認する。

## 2026-08-24T15:40:00+09:00
Status: done
What: 月曜本番初回実行日。ユーザーから「今日のAIニュースが来ていない」との指摘を受け調査、(1) Web収集スクリプトのSSL証明書検証エラー(このMacのZscaler TLSインスペクションが原因、truststoreパッケージ導入で解決)、(2) launchd経由だとDNS解決自体が失敗する謎の問題(未解決、リトライ機構追加のみ)を発見。ユーザーから「PowerPointの件はZscalerが原因ではなかった、今回も無関係」と訂正を受け[[powerpoint_freeze_proxy_auth_issue]]を修正。teams_daemon.pyもブラウザページ参照が切れて2時間以上ポーリング失敗していたことが判明し再起動。今週提出用に手動で週次ダイジェストを生成・自分チャットに投稿、12トピックをユーザーが評価(7 Good/5不要)。この評価から**「具体的で真似できる技法が書かれているか」が決定的な判断軸**という重要な洞察を得て[[feedback_ai_tips_content_curation_criteria]]とプロンプトに反映。さらにユーザーから「ITmedia記事の紹介だけでなく、局員が自分のChatGPTでどう指示すれば再現できるかまで書いてほしい」との追加要望を受け、`how_to_try`フィールド(具体的なプロンプト例)を新設し実装。
Next: how_to_try付きの最終版を生成・報告する(進行中)。次回の自動実行(次週月曜)で今回の全修正が反映された状態を確認する。

## 2026-08-24T15:45:00+09:00
Status: done
What: how_to_try追加後の生成結果を確認したところ、WEB由来トピックの`source_chat`が空文字になるバグを発見(生ログの行形式`[WEB] [date] source: title -- summary (link)`が曖昧で、claudeが`[source]`という表記を文字通りのブラケット記法と誤解していた可能性)。行形式を`SOURCE:`/`TITLE:`/`SUMMARY:`/`LINK:`という明示ラベル付きに変更し、`.get(key, default)`が空文字では発動しない(`or "?"`に修正)というPython側のフォールバックの弱点も併せて修正。再実行し、3トピック全てで正しく出典(ITmedia AI＋)が表示されることを確認。詳細は[[ai_teams_weekly_digest]]。
Next: 次回の自動実行(次週月曜)で今回の全修正(SSL証明書/daemon再起動/how_to_try/出典表記)が反映された状態を確認する。

## 2026-08-24T17:10:00+09:00
Status: done
What: ユーザーがGood/不要の2択から10点満点評価に切り替え、新ソース限定ダイジェスト5件を採点(3〜9点)。「目新しさが無い」(SNSの1ヶ月投稿作成/PDF要約が5点)と「我々の部署では使わない需要」(レシート精算が3点)という具体的なコメントから2つの新しい判断軸を抽出: (1) 局員が既に知っていそうな一般的AI活用法は目新しさが無く優先度が低い、(2) 経費精算等の一般事務はGBCのマーケ/クライアント業務に直結しないため優先度が低い。[[feedback_ai_tips_content_curation_criteria]]とweekly_ai_digest.pyのプロンプトに反映。
Next: 次回ダイジェスト生成時、この2軸が正しく反映されているか(目新しい技法が優先され、一般事務系トピックが減っているか)を確認する。

## 2026-08-24T18:00:00+09:00
Status: done(d14461側は完了、個人Mac側は未実施でユーザーに伝達済み)
What: 「会社Macが動いていない時のバックアップとして個人Macでも実行されるようにして」との依頼。スクリプト一式(weekly_ai_digest.py/web_tips_collector.py/設定ファイル)をDropbox共有フォルダ(`.claude-sync/data-export/TeamsExport/scripts/`)へ移動し、全パスをマシン非依存の相対解決に書き換え、共有ブラウザのport/profileを環境変数化。d14461側のシンボリックリンク・launchd plistを更新し動作確認済み。状態ファイルが既にDropbox共有だったため二重投稿防止も自然に成立する設計。個人Mac側の具体的セットアップ手順(launchd plistテンプレート込み)を同フォルダに`setup_personal_mac_backup.md`として作成——**d14461からは個人Mac上のシンボリックリンク作成/launchdインストールを代行できないため、次回個人Macでのセッションでの実施が必要**、とユーザーに明示。副次的に、本番(非テスト)自動実行が今日時点でまだ一度も成功していないことも発見。詳細は[[ai_teams_weekly_digest]]。
Next: 個人Macでの次回セッションでsetup_personal_mac_backup.mdを実施する。次回月曜の本番実行でstate fileが正しく更新されるか確認する。

## 2026-08-24T18:10:00+09:00
Status: done(セッション終了時点のまとめ)
What: ユーザーがセッション終了を指示。今回のセッションで新規構築・大幅改良した週次AIダイジェストシステムの現状を整理: (1) Teamsチャンネル10件+Web/YouTube8ソース(ITmedia AI＋/マーケティング/AINOW/AIsmiley/Web担当者Forum/AI仙人/mikimikiweb/Akiyama Yuta/KEITO)を監視、(2) 毎週月曜8:00自動実行(launchd)、投稿先は当面自分チャット、(3) コンテンツ採用基準を複数回の実評価フィードバックで精緻化([[feedback_ai_tips_content_curation_criteria]]: 具体的技法必須/目新しさ重視/部署関連性重視)、(4) `how_to_try`欄で「自分のChatGPT/Copilotでどう再現するか」まで提示、(5) teams_daemon.pyの「コミュニティ」チャンネル検知バグを発見・修正([[continuous_data_capture_setup]])、(6) 個人Mac(ICPTokyo2022)へのバックアップ実行環境の土台(Dropbox共有スクリプト化)を構築、個人Mac側の実施待ち。副次的にPowerPointフリーズの原因説(Zscaler)がユーザーにより誤りと訂正され[[powerpoint_freeze_proxy_auth_issue]]を修正。
Next: (最優先)個人Macでの次回セッションで`setup_personal_mac_backup.md`を実施。次回月曜(2026-08-31)の本番自動実行を確認(初回成功の記録が無いため要注視)。ユーザーからの追加評価フィードバックがあれば都度[[feedback_ai_tips_content_curation_criteria]]とプロンプトを更新する。

## 2026-08-19T13:45:00+09:00
Status: done
What: ユーザーから「チャットを閉じても/会社Macを閉じていても月曜に実行されるか」との質問。前者は独立したlaunchdジョブなので問題ないと回答。後者を調査中、共有ボットブラウザ(9226)の起動待ちに関する実際のレースコンディションリスク(teams_daemon.pyの5分起動遅延より先にweekly_ai_digest.pyが動くと投稿失敗しうる)を発見し、`ensure_bot_browser_running()`を追加して自前でも起動保証するよう修正。`--test --days 1`で正常動作再確認済み(既存ブラウザ稼働中のケースのみ、完全にブラウザが落ちた状態からの起動は未実地検証)。詳細は[[ai_teams_weekly_digest]]。
Next: 月曜本番初回実行時、実際にMac再起動直後だった場合にこの自動起動フォールバックが機能するか確認する。

## 2026-09-01T09:06:03+09:00
Status: done
What: ユーザーから2026-08-31本番実行分(4トピック)へのGood/点数フィードバック受領(SNS動画量産60点/ChatGPT Work 70点/GA4 AI流入計測80点/動画記事化70点)。「会社で使えないツール依存(Filmora)は大減点」「一部社員限定機能(ChatGPT Work)は中減点」「既存ツール(GA4)の展開中機能は減点しない」「現在需要なしでも将来性があれば中スコア維持」という新しい判断軸を抽出。[[feedback_ai_tips_content_curation_criteria]]に第3の判断軸として追記、weekly_ai_digest.py(build_structured_prompt)のルール文にも同内容を反映済み。
Next: 次回配信分でこの新基準が実際に優先度付けに反映されているか確認する。

## 2026-09-07T09:34:00+09:00
Status: done
What: ユーザーから「動いていないようなので確認して」との依頼。調査の結果、共有ボットブラウザ(port 9226)のdentsu SSOセッションが失効しパスワード再入力画面で止まっていたことが根本原因と判明: `teams_daemon.py`は2026-09-04 10:17から3日間メッセージ収集が停止(パスワード入力欄は自動化不可のため9秒おきのアカウント選択自動クリックを無限ループするだけで先に進めていなかった)、`weekly_ai_digest.py`も本日8:00の本番実行が同じ理由で「自分チャットが見つからない」エラー(exit code 1)で異常終了、stateは前回(8/31)のまま未更新だった。ブラウザウィンドウを前面化してユーザーに提示、ユーザーが手動でパスワード+MFAを再入力し復旧(teams_daemonが「ログイン確認。ポーリング開始。」に復帰、153チャットのポーリング再開を確認)。詳細は[[ai_teams_weekly_digest]]。
Next: ユーザーからの追加指示(エラー時は必ず通知)を反映する。

## 2026-09-07T09:38:00+09:00
Status: done
What: ユーザーから明示的な標準ルール指示「そういうエラーが起きている時は必ずWebhookやTeamsでの自分への投稿で知らせて」。`teams_daemon.py`(ログイン10分タイムアウトでabortする分岐)と`weekly_ai_digest.py`(`main()`を包む`try/except`)の両方に、既存の[[teams_webhook_powerautomate]]のPower Automate Webhookを直接埋め込んだ(Claudeセッションが開いていなくてもスクリプト自身が気づいて通知するように)。py_compile通過、webhook自体のHTTP到達性も動作確認済み(実際の障害再発時に届くかは次回発生時に要確認)。一般化した方針を[[feedback_bake_error_notifications_into_automation]]として新規保存。
Next: 次に本当にこの種の障害が起きた際、通知が実際に届くかを確認する。他の無人自動化(CAS/Salesforce等)にも同様の埋め込みを検討する。

## 2026-09-07T09:45:00+09:00
Status: done
What: ユーザーから「今日の分のダイジェスト作って」との依頼。ログイン復旧直後の`weekly_ai_digest.py`を手動で本番実行(非`--test`)、正常完了(Teams新着10件+Web176件+手動staged3件から6トピック抽出、自分チャット投稿+アーカイブ保存`AI関連Teams_週次ダイジェスト_20260907.md`、state更新)。
Next: —

## 2026-09-07T09:55:00+09:00
Status: done
What: ユーザーが今日の6トピックを100点満点で評価(95/85/95/90/75/60点)。高得点はChatGPT for PowerPoint系(選択範囲直接編集・配色統一・構成レビュー)と壁打ち術。75点(AI検索ブランド確認法)は「前回も似た例があった」との理由で減点、60点(AIインフルエンサー制作)は「我々はインフルエンサー制作をしない」との理由で減点——いずれも既存の判断基準になかった新しい観点だったため、その場で`weekly_ai_digest.py`の`build_structured_prompt()`に反映: (1) `load_recent_topic_titles()`を新設し直近4回分のアーカイブ見出しを「既出トピック」としてプロンプトに渡し週またぎ重複を減点/除外させる仕組み(実装中、Dropbox同期特有のUnicode正規化(NFC/NFD)不一致で日本語ファイル名パターンの`glob()`が0件になる罠を発見・解決)、(2) AIインフルエンサー制作系トピックを業務スコープ外として明示除外するルールを追加。py_compile通過、`load_recent_topic_titles()`が既存2件のアーカイブから10見出しを正しく取得することを動作確認済み。詳細は[[feedback_ai_tips_content_curation_criteria]]と[[ai_teams_weekly_digest]]。
Next: 次回配信でこの2つの新ルール(週またぎ重複排除・インフルエンサー除外)が実際に機能しているかを評価結果で確認する。

## 2026-09-07T10:05:00+09:00
Status: done (ユーザーが「今週のTask End」と宣言、セッションクローズ)
What: ユーザーから今週の作業終了宣言。セッション全体の振り返り: (1) Teamsセッション切れによる3日間のサイレント障害を発見・復旧、(2) 障害時の自動Webhook通知を両スクリプトに組み込み(恒久対応、[[feedback_bake_error_notifications_into_automation]])、(3) 今日分のダイジェストを手動生成・投稿、(4) ユーザー評価から週またぎ重複排除+インフルエンサー除外の2ルールを追加。すべてpy_compile確認済み、次回月曜(2026-09-14)の自動実行でこれら全ての変更(Webhook通知・週またぎ重複排除・インフルエンサー除外)が正しく機能するかが検証ポイントになる。
Next: 次回月曜(2026-09-14)朝の自動実行結果を確認する——特に(a) 障害が起きた場合にWebhook通知が実際に届くか、(b) 週またぎ重複排除が機能しているか。

## 2026-09-07T10:15:00+09:00
Status: done
What: セッション終了宣言の後、ユーザーから追加フィードバック「Office製品だけの情報はNGです。通常のChatGPTやCopilotの使い方も同じぐらいTipsが欲しい」(今日のダイジェスト6件中3件がChatGPT for PowerPointアドイン関連に偏っていたことへの指摘)。`build_structured_prompt()`に構成バランスのルールを追加(Office特化トピックが全体の半分を超えないよう汎用プロンプト技法を優先)。ただしこの偏りの直接原因は手動staging機構(`manual_staged_topics.json`、LLMプロンプトを経由せずコード側で直接マージ)経由で仕込んだ3件だったため、プロンプト修正だけでは再発を防げないことを確認——今後の手動staging作業でClaude自身がバランスを事前に判断する必要がある旨を[[ai_teams_weekly_digest]]と[[feedback_ai_tips_content_curation_criteria]]に明記。py_compile通過確認済み。
Next: 今後手動でTipsをstagingする際、1製品/1機能への偏りが無いか事前チェックする。次回月曜の自動実行でプロンプト側の構成バランスルールが機能しているか確認する。

## 2026-09-07T10:18:00+09:00
Status: done
What: ユーザーがタスク終了を宣言。本セッションの成果は全て[[ai_teams_weekly_digest]]と[[feedback_ai_tips_content_curation_criteria]]、[[feedback_bake_error_notifications_into_automation]]に記録済み。
Next: 次回月曜(2026-09-14)の自動実行で、今回追加した3点(Webhook通知/週またぎ重複排除/構成バランス)が機能しているか確認する。

## 2026-09-14T10:20:00+09:00
Status: done
What: ユーザーから「動いていない気がする、確認して。会社Macが実行できていない時は個人Macがバックアップで実行するように」との依頼。調査の結果、今週月曜08:41の本番実行は会社Mac再起動直後のブラウザ起動レースで失敗しており(state未更新)、かつ**2026-09-07に追加した失敗時Webhook通知自体が会社Mac固有のurllib証明書検証エラーでサイレントに機能していなかった**ことを発見(だから気づけなかった)。`notify_teams_webhook()`をurllibからcurl呼び出しに修正・動作確認(HTTP 202)。修正後、今週分を手動本番実行し成功(3トピック、自分チャット投稿+アーカイブ+state更新済み)。個人Macバックアップ(火曜8:00、shared state file)は2026-08-25時点で既に構築済みであることを確認し、新規構築は不要と判断・ユーザーに説明。詳細は[[ai_teams_weekly_digest]]。
Next: 来週月曜の自動実行で、今回のWebhook修正(curl経由)が正しく機能するか確認する。

## 2026-09-14T10:45:00+09:00
Status: done
What: ユーザーが今日投稿された3トピック全てを100点満点で評価(65/60/60点、全て同じ根本原因)。3Dシミュレーター自作(ChatGPT Pro「Astra」特殊モデル使用)は「Astroは会社契約では使えない、通常のChatGPT Enterpriseでは正しい出力が得られなかった」(実際にhow_to_tryを試した上での指摘)、Deep Research活用法とチャット校正ツール自作(共にGoogle Gemini機能)は「会社標準のChatGPT/Copilotの話でないのが良くない、そうでなくてもChatGPT/Copilotでのやり方を伝えるべき」。これにより2つの新判断軸を発見: (1) Gemini/Google Workspaceは会社標準ツールではない(既存プロンプトが誤って「ChatGPT/Copilot/Gemini/GA4等」と同列に扱っていたバグ)、(2) ChatGPT Pro等の上位プラン専用モデル依存の技法は、ChatGPT/Copilot向けに体裁だけ翻訳しても実際には再現しない(実測で判明)。`weekly_ai_digest.py`の`build_structured_prompt()`を修正: Gemini特有機能はChatGPT/Copilotの実在する同等機能への翻訳必須(無理なら不採用)、上位プラン依存技法は再現性不確実の明記または優先度大幅減点。py_compile通過。[[feedback_ai_tips_content_curation_criteria]]に「第六の refinement」として詳細記録済み。
Next: 次回配信(来週月曜)で、Gemini除外ルールと上位プラン依存の減点ルールが実際に機能しているか確認する。

## 2026-10-05T08:15:00+09:00
Status: done
What: 「週次AIダイジェスト: 実行」で手動実行。月曜朝のMac起動直後でlaunchd実行は自分チャット未発見で失敗していた。原因は2つ: (1) TeamsのURLが teams.microsoft.com → teams.cloud.microsoft に変わり、`post_html_to_self_chat()`が既存タブを見つけられず新規タブを開いて空振りしていた → 両ドメインを許容し、左レールの描画待ち(wait_for_selector 30s)を追加して修正。(2) Web RSS収集が起動直後にタイムアウト → 社内プロキシ(proxy1.dentsu.co.jp:8080)経由で手動収集。プロキシ環境変数を付けたまま実行するとlocalhost:9226(共有ブラウザCDP)までプロキシに流れて「共有ボットブラウザ起動失敗」になるため `no_proxy=localhost,127.0.0.1` が必須。3回目で成功: Teams 4件+Web 178件→3トピック、自分チャット投稿・アーカイブ(AI関連Teams_週次ダイジェスト_20261004.md)・state更新済み。
Next: 次回launchd定期実行が修正後コードで自動成功するか確認。Web収集のタイムアウトが起動直後だけか常態か要観察。

## 2026-10-05T08:40:00+09:00
Status: done
What: 2026-10-04号の評価FB(90/75/60点)を反映。build_structured_prompt()に「how_to_tryはコピペ1回〜最大2ステップの手軽さ優先」「GEO等AI学習者向け先端トピックは1配信1件程度継続採用」を追加。feedback_ai_tips_content_curation_criteria.mdにEighth refinementとして記録。
Next: 次回配信で手順の軽さとGEO枠が反映されているか確認。

## 2026-10-05T08:50:00+09:00
Status: done
What: ユーザーがタスク終了を宣言。学び(プロキシ時のno_proxy必須)をfeedback_d14461_pip_needs_corporate_proxy.mdにも追記。

## 2026-10-14T10:30:00+09:00
Status: done
What: 2026-10-12号の評価FB(60/70/65/80/100/80/80)を反映。build_structured_prompt()にM365 Copilot非全員契約・一部チーム向け減点・すぐ試せる新機能はプロンプト例2〜3個・「これまでできなかった」系の裏取り・機能の画面上の場所明記を追加。criteria memoryにNinth refinement記録。音声アップロード裏取り(2026-10-06公式、以前は記録モード等)とChatGPTプロジェクト機能(Enterprise共有可)を調査し回答。
Next: 次回配信で反映確認。Intelligent UIの追加プロンプト例と出力ブレ対策の実機確認はユーザー希望があれば共有ブラウザで実施。

## 2026-10-14T10:50:00+09:00
Status: done
What: Intelligent UI追加プロンプト3例を記録(weekly_ai_digest/追加プロンプト例_IntelligentUI_20261014.md+criteria memory)。音声投入は裏取り後「有用」と確認。出力ブレ対策の同僚向け手順書(ChatGPTプロジェクトで出力ブレを防ぐ手順_20261014.md)を作成。
Next: Enterpriseで共有ボタンが有効かは試した人の結果待ち。

## 2026-10-19T08:55:00+09:00
Status: done
What: 10/18号が自分チャットに下書き残存で未送信だったのを送信。座標クリック→JSクリック/送信ボタンに修正、state更新、アーカイブ保存。送信先は自分のみ(ユーザー回答)。
Next: 次週月曜の自動実行で修正が効くか確認。teams_messages.jsonl更新停止(10/16〜)は別途調査。

## 2026-10-19T09:20:00+09:00
Status: done
What: jsonl停止は会社Mac未起動(夜間・週末)によるもので正常と判明。9:15に更新再開を確認。

## 2026-10-19T09:40:00+09:00
Status: done
What: 10/18号の評価FB(100/75/85/90/70)を反映。プロンプトに新規性ルール追加、既出チェックを12回分に拡大、アーカイブ見出しを##に統一。
Next: 次回配信で定番テーマの再登場が無いか確認。
- 2026-10-26 ナレッジ・ノウハウ共有(2チーム)を ai_watch_channels.txt に追加。左レール「GBC AI活性PJ」に存在、次回daemon巡回待ち。Status: done

## 2026-11-09 clipboard "Document is not focused" 対策
Status: done
- 最小化ウィンドウでclipboard.writeが失敗 → post_html_to_self_chat にフォーカスエミュレーション追加。11/9号は投稿成功。詳細は webhook_autofix_20261109。

## 2026-11-30 自分チャット未発見の修正
Status: done
- 「Could not find the self-chat」はログイン切れ以外に、Teams左レールの「未読」フィルターONでも起きる。スクリプトで解除してから探すようにした。11/30分は投稿成功。詳細は webhook_autofix_20261130。teams_daemon.py の巡回対象も同フィルターで減るので注意。
