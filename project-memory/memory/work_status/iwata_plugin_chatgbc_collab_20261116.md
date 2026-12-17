---
name: iwata_plugin_chatgbc_collab_20261116
description: 岩田さんのAPAC営業戦略プラグイン(2zip)の評価とChatGBC連携案の検討開始ログ
metadata:
  type: project
---
Status: in_progress
- 2026-11-16: plugin.zip(apac-sales-strategy-partner 0.3.0: market-opportunity/sales-dialogue/pitch-support)と plugin (1).zip(cxo-meeting-prep-dentsu-bp 1.0.0)を精読。ChatGPT Web版プラグイン形式(com.openai)。外部接続なし・社内データ非同梱が特徴。
- 連携案: ChatGBCの社内知見(事例/駐在員/CCS/SF)を、プラグインの「拠点情報」入力(第2段階)に供給する形。詳細は会話内。
- Teams原文(岩田さんの共有メッセージ)はexport内で未発見。
- 次: 岩田さんの意図確認(統合の想定形)、実Web版での試験。
[[gbc_intelligence_engine_project]] [[agency_os_deploy_tools]]

## 2026-11-16〜17 同一チャット併用テスト（会社ChatGPT・9226）
- 両プラグイン(APAC営業戦略パートナー/CxO Meeting Prep)は会社ChatGPTに**導入済み**。ChatGBCは「スキル」(gbc-ai-agency)。
- 呼び出し: プラグインは `@`、スキルは `/`。1つの入力欄に `@APAC…` と `/ChatGBC` のチップを並べて送信可。思考量は「超高」で実施。
- テストチャット: https://chatgpt.com/c/6afacd39-9018-8338-ae40-f9c7ab622db7 「Maruti Suzuki営業分析」(出力全文: iwata_plugin_chatgbc_test_output_20261117.txt)
- 結果: 併用成立。第1段階(公開情報)→第2段階(ChatGBCのSF案件/駐在員/クレデン照合)まで連携。ただしチーミングは「同一セッション内の複数視点レビュー」で独立サブエージェントではない(ChatGBC自身が明記)。
- 未確認: APAC側スキルが実際にロードされたかのUI表示は「Used gbc-ai-agency skill」のみ。出力構成はmarket-opportunityに沿う。
- 残課題: 第1段階の独立性(ChatGBCが検索前に呼ばれた)、岩田さん向け評価メモ作成。
Status: in_progress

## 2026-11-17 評価メモ作成＋思考量Medium再テスト
- 評価メモ: iwata_plugin_chatgbc_eval_memo_20261117.md（岩田さん向け）。Medium結果は §5。出力: iwata_plugin_chatgbc_test_output_medium_20261117.txt
- Medium(1m27s)で完走。型は同等、SF案件(CASE 7068等)を見落とし。次: 「SF案件を必ず検索」指示つきMediumの再確認→岩田さんへ送付。テスト用スクリプト: scratchpad t.js(@APAC+@ChatGBC、矢印キー数で思考量。1=中程度)。
Status: in_progress
- 2026-11-17 判断: SF案件の取得は本テストの必須ではない／スキル呼び出し不明は課題として掲載。岩田さん向け説明文: iwata_plugin_chatgbc_message_20261117.md（送付はユーザー）。
Status: in_progress
- 2026-11-17: 岩田さんTeams(11/16)で「ピッチ支援Skillの連携」が主眼と確認。模擬ブリーフ(Maruti e VITARA指名提案)で@APAC+/ChatGBC Mediumテスト→連携成立。評価メモ§6、説明文に追記案。出力: iwata_plugin_chatgbc_test_output_pitch_20261117.txt。次: 実ブリーフでのPOC(矢野さん案件)。
Status: in_progress
- 2026-11-17: 説明文を短縮版に改訂（iwata_plugin_chatgbc_message_20261117_01.md）。ChatGPT共有URL作成（ワークスペース内のみ閲覧）: ピッチ支援 https://chatgpt.com/share/e/6afb9c66-c300-833b-b56c-26ed191a6601 / 営業先探索(Medium) https://chatgpt.com/share/e/6afb9c93-8878-833a-82b3-a5a6f0489aa3 。方針: 思考量は常に中程度(言及不要)、課題・拠点情報入力欄・CxO併用は書かない。
Status: in_progress
- 2026-11-17: ユーザーが文面を修正して岩田さんへ返信済み。岩田さんの返信待ち。最終文はTeams exportにまだ無い(09:16時点)。返信が来たら §POC・ピッチ支援の次工程を進める。
Status: in_progress

## 2026-11-17 09:50 岩田さんの返信を確認
- 返信(Teams、export未反映のため9226のTeamsタブから直接読み取り): ①「アウトプットのレベルが緩い。最適化が必要。叱って再出力させた」＋再出力リンク https://chatgpt.com/s/t_6afba05dabb481b8a757ab955403625e ②「このくらいが初期で出るといい」③中村「考えてみます」④「途中の章が1〜2とかで端折られてしまった」。
- 再出力(STANDARDモード/Instant)は第0,1,2,6,7章のみ。plugin標準の第0〜9章のうち第3〜5章(課題・顧客ヒアリング・社内確認=ChatGBC接合点)が欠落。再出力本文: scratchpad iwata_reoutput.txt
- 次: 改善案(下記)をユーザーに提示。実施はユーザー判断。
Status: in_progress
- 2026-11-17 10:10 岩田さんの追加返信: 「Skillの修正を試みる／今月使用量が残り5%」。ユーザー提案(1回目は選択式で出し詳細は2回目以降)に対し、岩田さん「APAC現地営業リーダーが使う想定。DeepSearchのように1回で叩きを出したい。辛抱強くない人は途中で諦める」。開発チャットの区切り方に不慣れ。
- 原因仮説: staff-output.md 3行目「目的・制約に応じて分量を調整し」が章省略の許可になっている。章必須・分量配分・続行導線の規定なし。references計約3.2万字。
- 提案方針: 1回完結は維持(章必須+章別字数配分+詳細は付録)/末尾に続きワンクリック/修正案はClaude Codeで作成(岩田さんの枠を使わない)。
Status: in_progress
- 2026-11-17 10:30 岩田さん新着: 「このマルチのピッチに実ブリーフ資料はあるか(ファイル読込にも対応設計)」＋説明書 APAC営業戦略パートナー_概要と使用ガイド_v0.4.4.docx(4Skill: market-opportunity/Proactive BD(新)/sales-dialogue/pitch-support)。保存: scratchpad dl/guide.docx, guide.txt。ガイドに「結論先出し・特定論点のみ指定可、調査の深さと表示分量は別」「質問ゼロ完結」「別チャット引継ぎ要約」あり。
Status: in_progress
- 2026-11-17 10:50 岩田さん: Skill修正後、中村さんの依頼文で再出力(GPT-6 Instant)。https://chatgpt.com/share/e/6afbac82-3f34-8339-be45-2c6d04c17279 (全文 scratchpad iwata_v2.txt)。所見: ChatGBCが「STANDARD・全6工程・第1回〜」と分割モードで動き、第0章重複・第4章欠落・第7章二重・第4〜6章を後続へ・社内案件(CASE 7068等)未取得で自己判定「部分成功」。1回完結とChatGBCのSTANDARD分割が衝突。方針案: プラグイン単独で1回完結→社内照合はChatGBC別ターン(Medium以上)、引継ぎ要約で渡す。
Status: in_progress
- 2026-11-17 11:10 ユーザー方針: 海外駐在員も今後ChatGBCを使える想定で考えてよい。構造の衝突はChatGBC側でも回避策を検討。調査: ChatGBC SKILL.md(skill_backup_20261116_v258, 96KB)。衝突点=Always-on #8(Staged delivery: Turn1メニューのみ/全部は3分割)、#6(結論先頭+社内リソース骨子の強制)、#1(アイデア前に必ずPack検索=独立仮説と衝突)、STANDARDモード名の自己申告、出力無制限。案: SKILL.mdに「Plugin Companion Mode」を追加(@プラグイン併用/『社内照合』指定で発動。メニュー・分割・結論先頭を免除し、固定スキーマの『社内照合ブロック』だけ返す。章立てには触れない)。まだ本番SKILL.mdは未編集(ユーザー確認待ち)。
Status: in_progress
- 2026-11-17 11:30 岩田さん新着: CxO Meeting Prep利用説明書(CxO_Meeting_Prep_利用説明書.docx)を共有、GBCテナントにも導入済み(未読・併用テスト未実施)。状況まとめHTML作成: work_status/iwata_plugin_chatgbc_status_20261117.html(図表中心、1ファイル)。未決: ①併用モード改修案に着手するか ②岩田さん返信の順序 ③修正版Skill提供前の確認。
Status: in_progress
- 2026-11-17 午後: 決定①(改修案に着手)=進める。候補版 `GBC-Knowledge/output/skill_candidate_20261117_companion/SKILL.md`(Always-on #10 Plugin Companion Mode追加、本番v258は未編集)＋改修案メモ iwata_plugin_chatgbc_companion_mode_proposal_20261117.md を作成。未テスト。決定②返信順序・③岩田さんへ事前確認は未決(ユーザー判断)。次: 検証用スキルでの2ステップ試験の許可確認。
Status: in_progress
- 2026-11-17 午後: ユーザー方針変更「2ステップは複雑で使われない。APAC専用のChatGBC派生版を作り、同時使用前提でチューニング」。派生版候補 `GBC-Knowledge/output/skill_candidate_20261117_apac_companion/SKILL.md`(name: gbc-ai-agency-apac、併用モード常時ON、単独利用ガードあり、SKILL.mdのみ・Pack未同梱)を作成。未テスト。運用=常に `@APAC` と `/ChatGBC-APAC` を並べて1回送信。課題: Pack同梱と週次/月次更新の二重化(派生SKILL.mdを本家から自動生成する案)。同時1回送信で章が崩れないか、独立仮説が守られるかが試験の焦点。
Status: in_progress
- 2026-11-17 14:50 派生版 **chatgbc-apac** を会社ChatGPT(9226、ユーザー個人Skill)に新規登録。Skill ID `6afbe9ea060081b89e1b6aa2dbde0926`（本家 gbc-ai-agency は 6a8e694f…、本家は未変更・live=v274）。名前はユーザー指定で gbc-ai-agency-apac→chatgbc-apac に変更。
  - 生成: `GBC-Knowledge/tools/chatgbc_apac/build_chatgbc_apac.py --src <本家Skillフォルダ> --out <出力>`（SKILL.mdだけ変換: frontmatter差替/冒頭ガード/Always-on #10/例外1文。素材は同フォルダ overlay_*.md。アンカーが無ければ停止）。Pack等は本家からコピー。
  - 反映: `tools/chatgbc_apac/push_apac.js`（CDP_PORT=9226 SKILL_ID=…。references/も送る。除外=SKILL.md別送・_meta.json・agents/assets・pptx）。新規作成はUI(chatgpt.com/skills/editor)の名前+説明+指示→「作成」→以後API。
  - 照合: 63個の.md/.py＋指示文が1文字一致。未同梱: dentsu_gtm_template_clean.pptx(バイナリ不可。併用版はPPTXを作らないので影響小)。safety=unchecked(要確認)。
  - 本家の更新(週次/月次)後は build→push_apac.js を再実行する必要あり。未自動化(次: monthly_update_company.sh 等に組込むか要判断)。
  - 試験(同時1回送信:@APAC＋/chatgbc-apac)は未実施。
Status: in_progress
- 2026-11-17 16:00 **chatgbc-apac 同時1回送信テスト(@APAC＋/chatgbc apac、会社ChatGPT、Instant、同じ模擬ブリーフ)**
  - v1(本家SKILL.mdに#10を足し「例外」で上書き)=不合格: 「実行モード：STANDARD」＋メニュー、第0章で停止。原因=古い規則#3/#6/#8が残り、Instantが例外を無視。両Skillは読込済み(pitch-support, chatgbc-apac)。
  - 対策: build_chatgbc_apac.py を**削除方式**に作り直し(衝突規則#2,#3,#6,#7,#8・戦略/チーム/PPTX章を捨て、検索・引用規則A–K・Pack説明・Always-on #1,#4,#5,#9だけ残す。89K→62K字)。先頭は tools/chatgbc_apac/overlay_top.md(併用ルール＋ブロック0〜6)。
  - v2=第0〜9章が1回で揃う・STANDARD/メニュー消失。課題: ブロック重複(私の指示が「差し込み枠＋末尾」の2回だった)・事例URL未掲載(担当者索引のみ参照)。
  - v3(現行, Skill version 36)=**合格**: 可視メッセージに第0〜9章(10章)＋社内照合ブロック1回、SF直接一致(Maruti Media AORピッチ)＋URL付き、駐在員7名、部署、クレデン、戻し表。2通目のassistantメッセージ(同ブロックの複製)は is_visually_hidden=true で非表示。出力: work_status/iwata_chatgbc_apac_test_instant_{,v2_,v3_}20261117.txt。
  - 残課題: ①Skill安全チェックが v35/36 で `blocked`(risk 2, label data_transfer)。v24は approved。再承認要の可能性、使用は可能だった。②追加試験(Medium/超高、実ブリーフ、別案件、CxO併用、本家ChatGBC単独の回帰)。③誤送信チャット3件(断片のみ。「APAC営業戦略案」「営業戦略分析案」「連携案内」)が会社ChatGPTに残存→削除は未実施(要許可)。④自動更新への組込はユーザー判断で保留(成功後に実施)。
  - 反映手順: build_chatgbc_apac.py --src <本家pull> --out <dir> → push_apac.js(CDP_PORT=9226 SKILL_ID=6afbe9ea060081b89e1b6aa2dbde0926)。入力欄操作の注意: 下書きがタブ間で残る(Meta+A,Backspaceで空に)、候補はクリックで選ぶ(Enterは候補が無いと送信になる)。
Status: in_progress

## 2026-11-17 夕 残課題①②③の着手
- ②完了: 誤送信チャット3件(連携案内/営業戦略分析案/APAC営業戦略案)を削除(PATCH is_visible=false, 200)。
- ①: chatgbc apac は Skill画面で「要レビュー」(理由=想定範囲外へのデータ送信の可能性)。「スキルを承認」ボタンあり。承認はユーザー判断のため未実施。`/` 候補には本家ChatGBCのみ表示(chatgbc apacは出ない)。
- ③: ユニ・チャーム ベトナム ペットケア(別案件)Medium試験は、「@chatgbc apac」が本家ChatGBCに解決され「STANDARDモード」で動いた=chatgbc-apacの試験として無効(チャット6afbf25a)。承認後に選択可否を確認して再試験が必要。試験スクリプト: scratchpad t2.js(@APAC は getByText でクリック)。
- この会社Macには GBC-Knowledge/tools/chatgbc_apac(push_apac.js等)が無い。再pushは元のMacで。
Status: in_progress
- 2026-11-17 夕(続): ユーザーがchatgbc apacの安全性を承認→@候補に出るように。Medium(別案件ユニ・チャーム ベトナム ペットケア、@APAC＋chatgbc apacチップ)=合格(第0〜9章+社内照合ブロック1回、STANDARD/メニュー無し、事例URL付き、駐在員5名、SF直接一致なし→不存在断定せず明記)。出力: work_status/iwata_chatgbc_apac_test_medium_vn_20261117.txt(チャット6afc0b68)。思考量表示は空で未確認。
- 本家ChatGBC単独回帰(Instant)=合格: 「STANDARDモード」+6領域メニューで従来どおり、APAC側の影響なし(チャット6afc0dfe)。
- 未了: 実ブリーフ試験(矢野さん案件、資料の場所待ち)、超高思考量、CxO併用、自動更新への組込。試験用チャット(ベトナム2件)は残置。
Status: in_progress
