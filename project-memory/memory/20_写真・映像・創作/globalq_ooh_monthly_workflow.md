---
name: globalq_ooh_monthly_workflow
description: 毎月のOOH海外事例(ZUNO掲載)をGlobal Q「OOH海外事例集」に格納→更新情報→Viva/Teams告知する手順と現状(2026-11-16確認)
metadata:
  type: project
---
ユーザー指示(2026-11-16): ZUNOに毎月載るOOH海外事例を、今後はClaudeがGlobal Qへ格納〜告知まで行う。[[globalq_4koma_publish_workflow]] [[f_globalq_vivaengage_post_as_globalq]]

**元**: セールスZUNO https://esq365.sharepoint.com/sites/dentsuSALESZUNO#/knowledge/id=NNNN (OOH局×BPM局の月次。例: 9154=6月, 9287=7月, 9473=8月, 9474=9月, 9475=10月。公開は月半ば〜末。ID検索は ZUNOのList `000d43ff-d882-4500-895f-c9fb07c3053f` を Title substringof('OOH') で。添付は `Shared Documents/Attachment/<ID>/`)。会社ブラウザ9226(ctx.request.getでDL可)。
**格納先**: https://esq365.sharepoint.com/sites/globalonedentsu/OOH/Forms/AllItems.aspx (「資料:OOH海外事例集」)。
**半自動(Power Automate、Global Qアカウント所有)**: ファイルが入ると List4(新着情報・ニュース)に「情報アーカイブのOOH海外事例集に「◯◯」がアップされました！」(12pt・拡張子なし・リンク付き)を自動作成し、globalq@から百々/中牧へ「プロパティ変更依頼」メールが飛ぶ。Flow: make.powerautomate.com ... flows/c2d65276-3414-4c4d-8950-3b00210637d3 (Global Qログイン要)。
**手作業だったもの**: Global Qトップの更新情報の体裁確認、Yammer(=Viva Engage)投稿「OOH局とBPM局とで毎月発行している「OOH海外事例◯年◯月」が発行されました！ ◆(レポートから事例タイトル抜粋) レポートはこちら <OOHライブラリURL>」+面白い写真を貼る。
**2026-11-16の状況**: ライブラリに2026年6〜10月分すべて格納済み(8〜10月は11/6に格納、List4 #814-816も作成済み、サイズはZUNO版と一致)。漏れなし。Viva/Teams告知の実施履歴はTeams/Viva上で確認できず(Viva投稿はGlobal Q名義・9232)。

## 2026-11-16 ユーザー決定
- 10月分まではViva告知不要(古い)。**11月号以降**を毎月Claudeが実施: ZUNO新着確認→OOHライブラリへ格納→List4更新情報(Power Automateは今後使わず自分で作成。体裁は#816の型)→Viva Engage(Global Q名義・9232)告知。Teams告知は無し。
- 文面案(下記)をユーザーに提示済み、承認待ち。

## 2026-11-16 自動化の構築(launchd)
- ユーザー決定: 毎月15日からチェック、未公開なら翌日以降も毎日確認、翌月15日まで続ける(それでも無ければTeamsにWARN)。**投稿確認は不要=11月号の文面承認後は自動投稿**。Power Automateフローはユーザーが無効化済み。
- 実装: `~/GlobalQOOH/run.sh`+`prompt.md`、launchd `com.nakamura.globalqooh`(毎日9:00起動、サイクル=15日〜翌14日、号が処理済み=`state/done_YYYYMM`でスキップ)。ログ `~/GlobalQOOH/logs/YYYYMM.log`。中身は `claude -p`(--dangerously-skip-permissions)がこのmemoryの手順を実行。Viva名義不一致/ログイン切れ時は投稿せず終了→翌日再試行。
- Viva文面は2026-11-16に承認済み。

## Viva投稿文面(承認済み 2026-11-16)
🌏️ OOH海外事例◯年◯月号が公開されました 🌏️
OOH局とBPM局とで毎月発行している「OOH海外事例◯年◯月」が発行されました！
◆<事例タイトル①>
◆<事例タイトル②>
◆<事例タイトル③>(レポート冒頭の3〜5件を抜粋)
レポートはこちら
https://esq365.sharepoint.com/sites/globalonedentsu/OOH/Forms/AllItems.aspx (URL後に半角スペース)
+面白い事例の写真1枚を添付(レポート内画像)。投稿者=Global Q名義(9232)を確認してから投稿。
