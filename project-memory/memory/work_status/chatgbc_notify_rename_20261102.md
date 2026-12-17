## 2026-11-02 ChatGBC月次更新の通知名をAgencyOS→ChatGBCへ変更 + CCS取得エラー対応
- 変更: monthly_update.sh「ChatGBC月次更新」/ monthly_update_company.sh「ChatGBC月次(会社)」(SHORT_JOB→ChatGBC月次会社) / weekly_credential「ChatGBCクレデン」/ weekly_salesforce「ChatGBC SF」/ monthly_freshness_check.py「ChatGBC月次」。launchdラベル(agencyos*)は据え置き。
- エラー: 個人Macの09:00月次でBot Chrome(9231)がCDPハング(10/26と同症状)→CCS取得失敗。WebhookAutoFixがChrome再起動済み。monthly_update.shにWebSocket疎通の事前確認を追加(ハング時は30秒待たず明確なERROR)。
- 残: 個人Macの9231 ChromeでCCS Explorerへ再ログイン→monthly_update.sh --force。Chrome定期再起動は未実装。
- Status: done (ユーザー対応待ちあり)

## 2026-11-02 追記: Bot Chrome自動再起動
- 新規 `.claude-sync/Scripts/bot_browser/ensure_bot_chrome.sh [port] [profile] [--check|--force]`: CDP無応答/未起動/稼働48h以上で同プロファイル(~/.chrome-profiles/dentsu-work-bot)を画面外再起動。再起動時はTeamsにINFO、失敗はWAIT。
- `install_ensure_bot_chrome.sh`: 個人Macで1回実行→平日8:50にlaunchd(com.nakamura.botchrome9231)。未実行(会社Macからは登録不可)。
- monthly_update.sh: 事前確認で無応答なら ensure --force を呼ぶ。個人Macでは未テスト。
- Status: pending-user(個人Macでinstall実行と--force再実行)

## 2026-11-02 追記2: 個人Mac月次完了/会社Mac GEM取得を3ヶ月ごとに
- 個人Mac側(アレココ・CCS)は09:35完了・Skill/Dify反映・照合OK。fetch_ccs_raw.jsの握りつぶしを修正、9229 Chromeも自動起動に。
- 会社Mac側: 14:00の実行でGEM取引先担当が「検索条件欄を開けない」で全局失敗(直URLがGEMホームに戻される。メニュー項目は非表示でクリック不可)。ユーザー指示「3ヶ月に1回でよい」→ monthly_update_company.sh で最新の完全取得(raw_20261021)から90日未満は取得を見送る(GEM_FORCE=1で強制)。次回取得は2027-01-19以降。取得スクリプト自体の修復は未着手。
- 実行中の旧ジョブ(14:00開始)は旧スクリプトのままGEMを失敗し続けている。停止は許可待ち。
- Status: pending-user
- 16:08 会社Mac月次も完了(Skill・Dify反映・照合OK, last_run_company=2026-11)。Status: done
