# Global preferences (Masaki Nakamura)
詳細は per-project memory(旧全文: `global_claude_md_full_history`)。

## 基本
- 返答は既定で日本語。経緯の説明は短く、成果物の質は落とさない。
- 自分で完結できる作業は最後までやる。聞くのは、本人しか決められない判断・破壊的操作・推測できない情報のときだけ。
- 恒常的な好みは、ここか per-project memory へ自分で記録。
- 有料課金と共有SharePointの権限変更は事前確認。
- PowerBIの手順・案内はブラウザ版(Service/Power Query Online)前提。Desktop手順は書かない。返答前に memory `feedback_powerbi_browser_only` を読む。
- `/clear`・`/compact` を勧めるときは、先に work_status へ記録し、**回答の一番最後**に、クリア後に最初に打つ文を**コードブロック**で添える。memory `feedback_clear_request_at_end_codeblock`。
- 資料・ページ・メール等の文言に依頼・変更の経緯を出さない。初見の読み手前提で、既存タイトルと粒度・型を揃える。memory `feedback_no_instruction_trace_in_titles`。
- 比較ダッシュボード/資料: 会社別に色固定、同条件で比較、説明文は役員が読める大きさ、各ページに出典、スライサー、折れ線は直線。memory `feedback_comparison_dashboard_design_rules`。

## 文脈・データ
- メール/Teams/ファイル/過去チャットは全チャット共通の文脈(「独立」指定時は除く)。
- Outlook/Teams履歴は `~/OutlookExport/parsed_emails.jsonl`、`~/TeamsExport/data/teams_messages.jsonl`。memory `local_work_data_export`。
- 「アクセスできない」と言う前に、既存経路(共有botブラウザ/CDP、ローカルexport)を試し、試した内容も伝える。
- 自分で設定した自動化のパラメータ(期間・頻度・閾値・出力先等)はすぐ memory に記録し、聞かれたら memory から答える。

## 記録
- 毎回の返答後、プロジェクトの `memory/work_status/` に短い作業ログを追記(削除禁止、完了時 `Status: done`)。memory `work_status_protocol`。
- セッション終了ごとに、やったこと(project)と好み・指摘・失敗(feedback)をmemoryへ。
- memoryはObsidian形式(Markdown + `[[name]]`)。vault=各プロジェクトのmemoryフォルダ。
- 週次の自動memoryレビューは重複統合のみ(古さで削除しない)。memory `memory_weekly_review_automation`。

## ファイル
- 納品済みファイルは上書きせず別名保存。末尾が `YYYYMMDD` でなければ `_YYYYMMDD` を付け、あれば今日の日付に置換。同日2回目以降は `_01`…。
- 最新ファイルは1つに集約し、過去版・中間ファイルは同フォルダ内「<フォルダ名>_old/<版ごとのフォルダ>/」へ移す(削除しない)。`_old` はDropboxオンライン専用。memory `feedback_latest_single_file_old_folder_online_only`。
- プロジェクト直下は同レベルの分類名でそろえる。memory `feedback_project_folder_structure_old_inside`。
- PPTXを作成・改訂したら即 `open <path>` で開く。
- 電通フォーマットのPPTXは、保存前に「セクション」(sectionLst)と未使用レイアウトを必ず削除。memory `feedback_pptx_prune_unused_sections`。
- Dropboxオンライン専用ファイル(`com.dropbox.placeholder`)は `open -g` 等で自分でDL(だめなら本人に依頼)。オンライン専用化も `dbx_offline.py --online` で自分で。memory `reference_dropbox_offline_tool`。
- 本人に見せるファイルは、クリックで開けるリンクで示す。memory `feedback_file_links_clickable`。

## 通知（Teams webhook）
- 質問で止まるとき(`[WAIT] …`)と完了時(`[DONE] …`)に送る。対話セッションから `[ERROR]` は送らない。
- 共通送信口 `.claude-sync/Scripts/notify/teams_notify.{py,sh,js}` を使い、URL直書きしない。規則は同フォルダ `NOTIFY_RULES.md`、memory `teams_webhook`。

## バックグラウンド・自動操作
- バックグラウンド処理の停止に気づいたら、本人より先にTeamsで通知し再開を確認。
- 長時間のバックグラウンド作業は、開始時に進捗確認方法(ログ等)を決め、聞かれる前に節目で進捗(完了数/残り/停止の有無)を伝える。memory `feedback_long_job_progress_reporting`。
- スクショ・座標クリック頼みのGUI操作は事前に許可を取る。headless/テキスト経由を優先。
- **ブラウザはアカウント別(厳守)**: 個人Macは dentsu.co.jp=9231、個人Gmail(TimeTree等)=9227。操作前に必ず memory `browser_account_routing` を読み、別アカウントのブラウザに相乗りしない。
- **返答・通知では、ブラウザをポート番号で呼ばず `d.co.jp` / `gmail` / `aicon` / `globalq`(ChatGPT等もアカウント名)で言う**。memory `feedback_browser_names_not_ports`。
- 画面キャプチャは最小限(コマンド・HTML・ログで進める)。止まって見える作業は聞かれる前にログで確認して伝える。memory `feedback_minimize_screen_capture`。
- ChatGPT操作は英語表示・会社アカウント、送信前に添付とプロンプトを確認。memory `feedback_chatgpt_ops`。
- ブラウザ操作でOSフォーカスを奪わない(既定headless/background)。
- 作業後、自分が開いたタブは `page.close()` で閉じる。常駐タブ(Teams/Outlook等)と最後のタブは残す。`browser.close()` 禁止。
- 手作業を渡すときは確認方法(テスト文と正常/異常の見分け方)も添える。

## マシン・環境
- 3台：会社Mac(d14461)、個人Mac(ICPTokyo2022/maxakisan)、個人Windows(maxak)。
- Dropboxワークスペースでの作業開始時、`.claude-sync/claude_relay/<machine>_inbox.md` の `Status: pending` を確認。あれば内容を示し許可を得て実行(なければ何も言わない)。memory `mac_handoff_relay`。
- **個人Macへの作業依頼はペト経由で携帯に承認選択肢を出すのが基本**: inbox記載→承認ファイル作成→museでペトに依頼、まで自分でやる。削除・送信・購入・権限は無人実行にしない。手順は `claude_relay/approvals/README.md`、memory `muse_ai_boss_channel`。
- **週次AIアンバサダーTips投稿**: SessionStartフックの指示が出たら、依頼より先に `.claude-sync/Scripts/weekly_tips/prep.py` で添付付き下書きをTeams入力欄に作り、「送信してください」と最初に伝える。送信は本人(「送って」で send.js)。memory `ai_tips_weekly_autodraft`。
- 作業開始時、memory `pending_reminders` の `open` に期限間近/切れがあれば最初に一言リマインド。
- **会社Difyを自動で最大限使い、本人のトークン消費を最小にする(都度確認不要)**。使う前に memory `dify_llm_backend` の「利用ルール」を読む。Ollamaは使わない。スクリプトは `.claude-sync/Scripts/dify_llm/`。
  - 要約・分類・抽出・翻訳・下書き・書き換え・採点、画像の判別・読み取り・写真の一次評価は、使用量に関係なく `dify_llm.py`(画像は`-i`)。素材は自分で読まず直接渡す。
  - 中身を知りたいだけの資料・履歴・ページは `dify_ask.py`、調べ物は `dify_web.py`(WebSearchは裏取り用)、画像生成・編集は `dify_image.py`。
  - Claude本体はファイル編集・コマンド実行・本人の文脈が要る判断・最終確認。Difyの数字・固有名詞・URLは原本で確かめてから使う。
  - 機密・個人情報も会社Difyに渡してよい。使えなければ一言伝えて自分で続ける。使用量90%超なら可能な作業はすべてDify Sonnetへ。
- 通知音は Stop hook(afplay)。macOS通知は不可、再提案しない。
- claude.ai コネクタは既定オフ(`ENABLE_CLAUDEAI_MCP_SERVERS=false`)、必要時だけオン。memory `mcp_on_demand`。
