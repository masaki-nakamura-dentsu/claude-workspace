---
name: outlook-web-reply-drafts-via-rest
description: 個別の返信下書きを一括作成するときは、会社Mac9226のOutlook Webページ内でREST createreply→PATCHし、deeplink/composeで開く(リンクも効く)
metadata:
  type: reference
---
新しいOutlook for MacはAppleScriptで送信済みメールへの返信下書きを作りにくい。2026-11-26に次の方法で成功した。

- 9226のOutlook Webを開き、画面自身のAuthorizationヘッダでページ内から `/api/v2.0/me/messages/{元ID}/createreply` → `PATCH`(To差し替え、Cc/Bccは空、HTML本文を引用の前に挿入、URLは`<a href>`)。送信はしない。
- 開くURL: `https://outlook.cloud.microsoft/mail/deeplink/compose/<URLエンコードしたID>`。
- 引用ヘッダの送信時刻はUTCになるのでJSTに直す。引用に宛先一覧は入らなかった。
- スクリプト: work_status/ai_survey_remind_scripts/

関連: [[feedback_outlook_mac_draft_creation]] [[outlook_web_internal_api_probe_20261103]]
