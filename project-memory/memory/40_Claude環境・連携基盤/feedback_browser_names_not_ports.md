---
name: feedback_browser_names_not_ports
description: Teams通知・ユーザーへの案内ではブラウザをポート番号でなく d.co.jp / gmail / aicon / globalq の呼び名で言う
metadata:
  type: feedback
---

ユーザーへの通知(Teams webhook)・返答で、作業用ブラウザを「9231」等のポート番号で呼ばない。呼び名は **d.co.jp / gmail / aicon / globalq**(ChatGPT等の他アカウントも同様にアカウント名で)。

**Why:** 2026-12-02 朝のログイン確認の通知がポート番号表記で、どのブラウザか分からなかった。
**How to apply:** 通知文・案内を書くときは [[browser_account_routing]] の表でポート→アカウント名に変換して書く。朝ログイン確認 `~/MorningLogin/check.js` は `SHORT` マップ(9226=d.co.jp, 9232=globalq, 9229=aicon, 9230=gmail)で対応済み。他の通知スクリプトに番号表記を見つけたら同様に直す。
