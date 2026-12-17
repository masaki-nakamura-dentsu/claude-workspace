# 自動修復 2026-11-27 KGI/KPIレポート定期保存 PDF保存失敗(N650893)
- Date: 2026-11-27 09:44-09:50 JST / Machine: company Mac
- Status: done
- 事象: 09:41-09:44 SharePointアップロードがHTTP 403(E_ACCESSDENIED)、4回とも失敗(3回目はページ遷移エラー)。
- 確認(読み取りのみ): 実行アカウント=中村本人、フォルダは存在、中村=フルコントロール+投稿、サイトのロックなし。
- 対応: コード・権限は変更せず通常実行を1回。09:47:39 KGIKPIレポート_20261127.pdf 保存成功、pending空。
- 原因: 一時的な403(詳細は未特定)。

# 自動修復 2026-11-27 Salesforce QBR DL(個人Mac) 9回再試行で18本未取得
- Date: 2026-11-27 12:40 JST / Machine: personal Mac
- Status: done(要ユーザー対応)
- 原因: pipeline_log.txt でSSOセッション切れ(myapps.dentsu.com SAML)。11/25から継続。9231ブラウザ(dentsu-work-bot)の再ログインが必要。自力突破しない方針で再実行せず。
- ユーザー対応: 9231ブラウザでSalesforceにSSO再ログイン(MFA)。直後 `node download_all_reports.js` か次スロットの自動フェイルオーバーで回復。pipeline_log.txtに「SSOセッション切れ」が出なくなれば完了。
