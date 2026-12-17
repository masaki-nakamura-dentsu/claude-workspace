# ChatGBC週次改善提案ジョブ構築
## 2026-11-11
Status: done
What: Scripts/ChatGBCWeeklyIdea/ を作成し launchd(水曜8:00、11/18開始)を会社Macに登録。開始前ガードのテストOK。実走(--force)は未実施。
Next: 11/18朝にTeams通知が届くか確認。

## 2026-11-11
Status: in_progress
What: アレココ右リンク追加+紹介ページ作成の相談メールを中村さんが送信(山本高さま・中牧さま宛、10:26)。許可待ち。許可後に紹介ページ本文作成(ChatGPT/Dify版リンク、初回インストール、ChatGPT不可はDify、トークン注意、更新履歴)。?q=リンクは「ChatGBCスキルを使って、…」の文章形式で配布(@文字列は不可、要実機確認)。
Next: 返信待ち→ページ本文づくり。

## 2026-11-11 午後 アレココにChatGBC紹介ページ(下書き)作成
Status: in_progress
What: 山本高さんから追加許可。9226(会社アカウント)のREST(sitepages/pages→savepage、JSON canvas)で https://esq365.sharepoint.com/sites/GBCarekoko/SitePages/ChatGBC（GBC-AIエージェント）.aspx (id=65) を下書き(未公開)作成。内容=版の比較表/ChatGPT版インストール手順/Dify版/使い方例/注意/更新履歴(11/02公開のみ)/問合せ先。出典=11/02公開メール。スクリプト ~/.local/share/claude-playwright/chatgbc_page.js(新規作成)・chatgbc_page_update.js(id=65上書き)。他の既存ページ・ナビには触れていない。
Next: 本人が内容確認→公開→トップページ右リンク一覧に「ChatGBC（GBC AIエージェント）」追加(公開後)。更新履歴は毎週追記。
再開時の一文: 「ChatGBCアレココ紹介ページの続き。work_status/chatgbc_weekly_idea_20261111 を読んで」

## 2026-11-11 夕 紹介ページのデザイン刷新(下書きid=65を上書き)
Status: in_progress
What: 中村さん「デザインが悪い・図表/画面を入れる・2ボタンを押しやすく」。Web調査(SharePointモダンページ/CTAボタン/ジャンプ率)の要点: 主ボタンは大きく高コントラスト・上部に置く、副次はテキストリンク、余白とセクションで区切る、画像上の文字ナビはモバイルで消える→画像カードは本文でも補う、ヒーロー画像は低く、人物写真は避ける。実装: HTML→PNGで画像6枚(hero/ChatGPT版・Dify版の大型ボタンカード(画像にリンク)/各3ステップ図/使い方例)を SiteAssets/ChatGBC にアップし、Image Webパーツ(linkUrl)で配置。Dify画面は実際のSSO画面をトリミング。ChatGPT画面は所有者視点でインストール表示が異なるため自作の入力イメージ。スクリプト: chatgbc_page_v2.js、画像生成 gen_cgbc_img.js(~/.local/share/claude-playwright/)。
Next: 本人確認→公開→トップのリンク追加。実画面のスクショ(ChatGPT/Dify)が欲しければ本人が撮影(Dify本体はOkta再ログイン要)。

## 2026-11-11 夜 紹介ページのリンク修正+プロンプト入りリンク検証
Status: in_progress
What: 中村さん指摘で修正: ①「ChatGPT版を開く」ボタン=プロンプト入りリンク https://chatgpt.com/?q=ChatGBC%E3%82%B9%E3%82%AD%E3%83%AB%E3%82%92%E4%BD%BF%E3%81%A3%E3%81%A6%E3%80%81%E6%AC%A1%E3%81%AE%E8%B3%AA%E5%95%8F%E3%81%AB%E7%AD%94%E3%81%88%E3%81%A6%3A%20(=「ChatGBCスキルを使って、次の質問に答えて: 」)、②インストールURL(https://chatgpt.com/skills?skill_id=6a8e694f429c81b8a9544812b9b8f080)は手順1の下にテキストリンクで配置。実機検証(9226): ?q= でプロンプト欄に入る(自動送信はされない)、送信するとChatGBC STANDARDモードが起動(@chatgbc文字列は起動しない)。検証用チャット「ベトナム即席麺市場分析」が1件残っている。ページは下書きのまま。
Next: 公開→トップのリンク追加。

## 2026-11-11 夜 GBC Teams登録者への自動アクセス付与(相談中)
Status: in_progress
What: 中村さん依頼=GBCのTeams(groupId 18a3594a-80fa-4bd7-9048-9f5dc03a7320)のメンバーにChatGBC(ChatGPT Skill)のアクセス権を自動付与。「Power Automateでできたはず」とのこと。memory/作業ログを検索したがChatGBC付与のPower Automateフローの記録は見つからず。既存の方法=ChatGPT backend-api POST /hazelnuts/<id>/share(targets principal_type=user)を手動スクリプトで実行(10/28、146名のDify名簿→ChatGPTワークスペース内52名に共有、94名はWS外で付与不可)。Difyは14グループ許可。
Next: 方式を本人と決める(案: 日次launchdでTeamsメンバー取得→未付与をshare)。
再開時の一文: 「ChatGBCのTeamsメンバー自動付与の続き。work_status/chatgbc_weekly_idea_20261111 の最後の節を読んで」

## 2026-11-11 夜 リンク別タブ化+インストール画像リンク / 付与フロー設計
Status: in_progress
What: ①紹介ページ(下書きid=65)を chatgbc_page_v3.js で上書き。Imageウェブパーツは別タブ指定不可(_self固定)のため、画像リンクは「テキストWP内の<a target=_blank><img>」に置換。ChatGPT/Dify両カード・補助テキストリンク・インストールリンクが全て別タブ(実DOMで_blank確認)。「ChatGPT版 はじめかた3ステップ」画像→インストールURLへ(別タブ)。②付与フロー方針=Power Automate「Teamsにメンバー追加時」トリガー(GBC Teams)→承認(Approvals)で中村さんにメール+Teams通知→手動でChatGPT付与→承認ボタンで本人に案内メール自動送信。付与自体はPA不可。既存GBC付与の手動方法=backend-api /hazelnuts/<id>/share。
Next: 本人にPAフロー手順を提示→構築。既存の類似フロー有無を確認。既存メンバー(全員)への一括付与は別途スクリプト。

## 2026-11-11 夜 Dify画像リンク+更新履歴(PoC〜)+付与フローをFlow APIで作成
Status: in_progress
What: ①紹介ページ(下書きid=65)を chatgbc_page_v4.js で上書き: 「はじめかた(Dify版)」3ステップ画像→Dify版(別タブ)、更新履歴を2026/09/08 PoC開始〜11/02公開の13行に(出典=work_statusとPoC資料。PoC開始日=9/8募集資料作成日で仮置き、要本人確認)。②付与フロー=aicon(9228、Flow API bearer、~/.local/share/claude-playwright/make_chatgbc_grant_flow.py)。「ChatGBC付与依頼」(id不明→一覧で確認)を **Stopped** で作成: トリガー=Teams OnGroupMembershipAdd(GBC groupId 18a3594a…)→UserProfile_V2→承認(カスタム応答「付与しました/対象外」、担当=masaki.nakamura)→「付与しました」ならメール(本人宛、案内ページリンク)。承認の通知はメール+Teams両方に届く。テスト用「ChatGBC付与依頼_テスト」(id 7dbc92d8-55a3-454b-9df0-ea4e63ad6f5e、手動トリガー、宛先=中村さん本人)を実行→承認待ち(本人が承認すると本人宛にテストメールが届く)。既存フロー「【追加】GBC局員異動情報(Teams)」(8e54556d)が同じGBC Teamsの追加を検知して山田さんへメール中=別フロー、触っていない。
Next: テスト結果確認→テストフロー削除→紹介ページ公開後に本番フローをStartedに。既存メンバー全員への一括付与はスクリプト別途。

## 2026-11-11 夜 ページ公開+アレココ右リンク追加+付与フロー本番開始
Status: in_progress
What: 本人確認OK→①紹介ページ(id=65)を公開(v1.0)。②アレココHome.aspxの右「クイック リンク」(分割バー間のWP)に6件目「ChatGBC（GBC AIエージェント）」追加(アイコン=ChatGBC thick4を同サイズ196px・同背景色でDocLib/…/アイコン画像/ChatGBC.png、別タブ)。home_add_chatgbc.js(checkoutpage→savepage→publish)。修正前canvas=scratchpad/home_backup_20261111.json。③付与フロー「ChatGBC付与依頼」(2c7b55d2-543b-4c98-952b-de208d8a924d)を本番Started。テストフロー削除。テスト承認→テストメール受信OK(本人確認)。④誤解の訂正: 山田さん宛メールは私が作ったのではなく、既存フロー「【追加】GBC局員異動情報(Teams)」(8e54556d、2022-01作成、2025-01更新、最終実行2026-10-05)の動作(GBC Teams追加→山田さんへ設定リマインド/SF権限/Yammer対応の依頼メール)。触っていない。⑤全員付与の確認: Graph token取得は自動モードに拒否(認証情報探索)→不使用。メンバー一覧はアレココ「158人のメンバー」パネルDOMから158名取得(panel_members.json)、ChatGPT WSはcg_lib.js/cg_match.js(accessToken=既存tools/chatgpt_skill.jsと同方式)で名前突合。現在Skill共有52名。
Next: match.json結果→WS内で未共有の確実一致のみ POST /hazelnuts/<id>/share。山田さんフローの扱いは本人判断。

## 2026-11-11 夜 GBC Teams全員の付与確認・実施
Status: done(山田さんフローの扱いと曖昧2名は本人判断待ち)
What: Teams158名(アレココパネルから)をChatGPT WSと名前突合: 既共有48(確実一致)、WS内で未共有の確実一致3名(若杉要・木村剛・石坂直樹)を share 付与(共有52→55、検証済み)。曖昧2名(小川智/小川聡、伊藤広貴/伊藤大貴=漢字不一致)は未付与、一致なし105名=WS外(ChatGPT契約なし)で付与不可。スクリプト cg_lib.js/cg_match.js/_cg_do.js。
Next: 曖昧2名の確認、山田さん宛て既存フロー(8e54556d)の扱い。以降の新規メンバーは「ChatGBC付与依頼」フローで通知。
再開時の一文: 「ChatGBC付与の続き。work_status/chatgbc_weekly_idea_20261111 の最後の節を読んで」

## 2026-11-11 夜 既存フロー「【追加】GBC局員異動情報(Teams)」にCC追加
Status: done
What: 中村さん依頼で、8e54556d-f67e-4344-bd1a-16213bc31ba3 の「メールの送信(V2)」に emailMessage/Cc=masaki.nakamura@dentsu.co.jp を追加(To=山田さんは変更なし、状態Started維持)。Flow API PATCH、反映確認済み。変更前の定義=scratchpad/f_backup_20261111.json。他の項目は未変更。次にGBC Teamsへ追加があったとき中村さんにもCCが届く。

## 2026-11-11 夜 「GBC各部紹介」配下をChatGBCのデータに追加(作成まで、反映は確認待ち)
Status: in_progress
What: 依頼=アレココHome「GBC各部紹介」以下をChatGBCのDBに。配下=局員構成ページ9本(Staffs_MD・DMD・HRMD/AP1/AP2/AP3/SP1/SP2/BD/SK/GyokanSomu)。部員名+担当を取得(MD・DMD・HRMDは画像のみで文字なし)。国内出向・海外出向は外部ページ(海外は駐在員一覧で既存)。業務関連の担当者一覧は既存(topic_expert Part1)。GBC-Knowledge/ に bureau_staff_source/scrape_bureau_staff.js(9226)、bureau_staff_20261111.json、generate_bureau_staff_pack.py、出力 output/agency_os_pack/experts/bureau_staff_index.md(69行)を作成。Skill/Difyには未反映。
Next: 反映方針の確認(Skill新規ファイル+SKILL.md案内、Dify新ナレッジ+検索ノード+公開=BP局索引と同方式、月次(会社)ジョブに取得を追加)。

## 2026-11-11 夜 部員紹介(bureau_staff_index)をChatGBCへ反映(依頼時のみ出す)
Status: done(ChatGPT版の「要レビュー」承認は本人待ち)
What: ①ChatGPT Skill: bureau_staff_index.md を新規ファイルで追加+指示文 SKILL_20261111.md(GPT作業/、tools/skill_add_bureau_staff.py で追記。依頼があったときだけ出す=Euromonitor同様、要件K相当をルーティング節に記載)。照合一致。反映前バックアップ output/skill_backup_20261111_bureau(v249)。②Dify: 新ナレッジ bureau_staff_index(3fca1a11-5989-4161-a2ee-4179383bca85)+検索ノード「知識検索 GBC各部紹介(部員)」(1792200000007、tools/dify_wire_bureau_staff_node.js)、指示文 SKILL_Dify_for_paste_20261111.md、公開名「20261111部員紹介追加」。下書きテスト: 「AP2部のメンバー」→名簿表示、「サントリーのベトナム展開の類似事例」→名簿は出ない。③月次(会社) monthly_update_company.sh に取得(scrape_bureau_staff.js)+生成を追加(bak_20261111あり、bash -n OK、未実走)。教訓: Difyの下書き保存APIは environment_variables を受け付けなくなった(400 extra_forbidden)→dify_prompt.js・dify_wire_bureau_staff_node.js から削除(dify_prompt.js.bak_20261111)。他のdify_wire_*.jsは未修正。fix_pack_links.py は非ASCII URLの前に空白を入れるので、生成側で quote 済み。
注意: Skillを保存した後 safety_check_status=blocked(v251〜253、risk 1/data_transfer)。11/10はユーザーが承認して approved だった。保存のたびに戻る可能性。ChatGPT側で承認が必要(本人操作)。

## 2026-11-11 15:30 部員紹介ChatGPT版の反映確認
Status: done(承認は本人待ち)
What: 9226(会社ChatGPT)のAPI(GET /hazelnuts/<id>)で確認。bureau_staff_index.md はSkillのファイル一覧に存在、latest_version_no=253、updated_at=06:03Z、safety_check_status=blocked(未承認)。承認画面が出ない=承認の通知UIは出ないが状態はblockedのまま。教訓: 会社Macのchatgpt_skill系は9224ではなく9226。確認用スクリプトはconnectOverCDP後にb.close()せず終了しないので注意(scratchpad/meta.js)。

## 2026-11-11 15:50 部員紹介 ChatGPT版 実機テスト
Status: done
What: 承認UIは本人側に出ず押せない。代わりに9226で「ChatGBCスキルを使って、次の質問に答えて: AP2部のメンバーを教えて」を送信 → AP2部9名の名簿が出典「GBC各部紹介｜2026年11月11日取得」付きで表示=反映・動作OK(safety=blockedでも使える)。テストチャット「AP2部メンバー紹介」が1件残る。

## 2026-11-11 夕 アレココ紹介ページの更新履歴に11/11部員紹介を追記
Status: done
What: id=65を checkout→save→publish で「2026/11/11 GBC各部紹介の局員構成(部員と担当)を追加(ChatGPT版/Dify版)。部員を尋ねたときだけ表示」の行を11/02の次に追加。公開版に反映確認。スクリプト scratchpad/hist.js、修正前canvas=scratchpad/chatgbc_page_backup_20261111.json。毎週追記ルールは継続。
