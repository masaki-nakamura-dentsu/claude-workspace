---
name: cas_expense_ui_and_chatgpt_work_sidepanel
description: CAS経費(cas-expense.dentsu.co.jp)の画面構造・交通費入力のセレクタと、ChatGPT拡張サイドパネルのWork経由でブラウザ操作させる方法(局員展開の検証用)
metadata:
  type: reference
---
局員向け「ChatGPT Work×ブラウザ操作」案内の検証(2026-11-18/19)で調べた内容。今後の再利用用。経緯は work_status/chatgpt_work_browser_feasibility_20261118。

## CAS経費の画面(会社Mac 9226、SSO済みなら自動通過)
- メニュー: 交通費 `/cas/kotsuhi_shinsei/railroad_bus_shinsei_edit`、会議費 `/cas/kaigihi_kosaihi/init_meeting?menuMode=02`、交際費 `.../init_traffic?menuMode=03`、一般経費 `/cas/ippan_sentaku/init`、国内出張 `/cas/travel/meirei/?io=kokunai`、海外 `?io=kaigai`、申請一覧 `/cas/shinsei_list?mode=shinseiList`、承認待ち `/cas/approve_list?mode=approveList`。
- jQuery Mobile系。メニューのクリックよりURL直接遷移が確実。
- 交通費の入力: 明細行 `#a_0` をクリックで入力欄が開く。使用日 `[name=usingDt]`=8桁数字を pressSequentially(fillは不可)/区間 `[id="div_shinseiList[0].txm10UsingSectionFrom:stationInput"]`(To も同形)=入力後に候補の駅名をクリック/金額 `[name=fixAmtJpy]`/備考 `[name=bikou]`/反映 `#reflectBtn`/一時保存 `#saveBtn1`→確認 `#applyConfarmDialog-popup` の「はい」で記録が作られる。
- 既定値: 費用負担部署10L20J0(GBC戦略企画部)、ジョブユニット10633725。申請者の通勤経路・片道運賃(1,043円)が画面右に出る(通勤定期の自動入力に使えそう)。
- 「ちゃぼみ＋」(出張専用AI)とCAS既存AIチェックがある。局員向け案との重複は、本人判断で今回は気にしない。

## ChatGPT拡張サイドパネル経由(ブラウザ操作の前提)
- chatgpt.com通常画面からの指示はブラウザ操作が読み取り失敗。拡張のサイドパネル `chrome-extension://hehggadaopoacecdllhhajmbjkdcmajg/codex-work-sidepanel.html`(中身は chatgpt.com/?surface=browser_side_chat のiframe)に指示を入れると動く。
- iframeは別オリジン。iframeのlocator(`[contenteditable=true]:visible`).fill()/press('Enter')。会話開始後は入力欄が2つ。
- **401対策(2026-11-19ユーザー発見)**: Workのブラウザ操作が「認証エラー(HTTP 401)」で失敗するときは、chrome://extensions のChatGPT拡張の詳細で「ファイルのURLへのアクセスを許可する」をONにすると操作できるようになった。局員向け案内の前提設定として要確認(本物のサイドパネルでもCDP経由でも、設定前は同じ401)。
- 検証でWorkはsmtkinを開いて読み取れた(31秒)。example.com読取は2回タイムアウト。

**Why:** ユーザーが局員へ案内する資料のために今後も使う。
**How to apply:** CAS経費やChatGPT Work検証の依頼時に最初に読む。実記録が作られる操作(一時保存・申請)は事前許可を取る。

## 2026-11-19 追加: GBC_CASスキル検証で判明したCAS画面の癖
- メニュー以外のURL直打ちは /cas/ トップに戻される。**トップ(/cas/?mode=top)から `a[href="…"]` をクリック**して開く(自動化でもWorkでも同じ)。
- ラジオ/チェックは本体inputが隠れている。表示ラベルをクリック、だめなら input を直接check(force)。選択後に欄が有効になるか確認(会議費の場所「その他」で失敗した)。
- 日付(出張の期間など)=欄クリック→8桁数字を1文字ずつ→別欄クリックで確定(2026/12/14+曜日、泊/日は自動)。カレンダーは使わない。
- 出張地=1文字ずつ入力→**スペースを1回**→1〜2秒でGoogle Places候補(大阪府大阪市等)が出る→クリック。滞在期間も必須。
- 一般経費は2段階: /cas/ippan_sentaku/init(精算区分・申請種別・内容)→「次へ」→/cas/kaigihi_kosaihi/init_general。立替は支払先・勘定科目が無効(不要)、請求書払いは必須(勘定科目は検索ダイアログ)。立替・事前は予定金額のみ、直接精算は明細行 `#a_0_tatekae`。
- 検証結果(Work+SKILL.md添付、サイドパネル): 会議費/一般経費(事前)/交際費/国内出張/海外出張/一般経費直接精算(現金他+勘定科目検索)=すべて一時保存+一覧確認まで成功。未検証=請求書払い(支払先・発注あり)。
- 試験ハーネス: sess.js(サイドパネルを開いたまま in_N.txt→out_N.txt、完了判定が早すぎることがある=実行中でも「ChatGPTの発言」が出る場合は一覧で実際の保存を確認)。JS dialogでプロセスが落ちるため uncaughtException を握りつぶす。

## 2026-11-26 追加
- 直接原価: `#juchuHatchuNo` に受発注ヘッダNo(H10-10桁)→Tabで件名表示、費用負担部署・JUは自動入力でロック。
- 請求書払い: 一般経費選択画面の `a.suppliers_dialog` / `a.accnt_cd_dialog`(iframe /cas/customer, /cas/accnt)→結果の名称リンクをクリック。次へで発注あり=/cas/zizen/init、発注なし直接精算=/cas/seikyu/init(振込口座はマスタ値が表示される)。
- サイドパネルが ERR_BLOCKED_BY_CLIENT のときは拡張の破損・消失を疑う(chrome://extensions と Default/Secure Preferences の disable_reasons を見る。2026-11-26に9226で発生)。
- 2026-11-26: 直接原価・請求書払い(発注あり/直接精算)もWorkで一時保存まで成功。検索に出る受発注ヘッダNoでもCAS経費で使えないものがある。Work実行中はMacをスリープさせない/別のCDP接続を張らない。「選択中タブのURLが許可対象外」は新しい会話+CASタブ選択でやり直す。
- GBC_CASは2か所: 電通ws skill 6afe91a706fc81b898ea7d543129a597 / GBC契約ws「Dentsu Inc. GBC２」skill 6b07c9c92fdc81918b88f21e56302470。更新時は両方(GBC側はUIでワークスペースを切替→終了後に電通へ戻す。ChatGBC自動更新が9226の電通wsを使うため)。

## ファイルの置き場(2026-11-26〜)
GBC_CAS関連はすべて Dropbox `Work/GBC_戦略企画部/GBC_業管&経理関連/GBC_CAS開発/`(README.mdあり)。スキル/GBC_CAS、配布、動画(字幕版+早送り版)、ツール、元データ。旧 `GPT作業/GBC_CAS`・`GBC-Knowledge/tools/` には無い。過去の記録にある旧パスはここに読み替える。早送り版は `ツール/gbc_cas_video_fast.py`。

## 2026-12-01 外貨の立替精算
- 外貨のまま入力できる。明細の「外貨」(`#currencyId`)→iframe /cas/frgncurrency で `#useDateId` `#currencyCodeTextId`(EUR) `#currencyAmount` を入れると換算レート自動→反映(`[name=btnOk]`)。円額を調べなくてよい。
- 書籍の勘定科目=5314000 新聞書籍費。支払先名 `#usingNm`、添付 `#a_recipt`→iframe file_upload の input[type=file]、一時保存 `#saveBtn1`→`#confirmDialog-popup` の「はい」。
- 画面遷移で beforeunload が出る。スクリプトを分けて実行するたびに新規タブを増やさない。

## 2026-12-01 差戻し伝票の修正
- 差戻し伝票は承認待ち一覧(ステータス差戻)から開く。JU検索=`a.ju_no_dialog`→iframe /cas/unitNo で `input[type=text]#unitNm`→`#list-search`→結果の `a[id="<JU番号>"]`。添付=`#a_recipt`→`#tempuFile`→`#add`→「閉じる」。保存 `#saveBtn1`→`#confirmDialog-popup`「はい」。
