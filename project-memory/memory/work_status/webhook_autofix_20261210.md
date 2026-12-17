
## 2026-12-10T09:47+09:00 KGIKPI PDF保存 9226接続不可
Status: done
What: 09:40の失敗は、Mac再起動(uptime 1分)直後でBotブラウザ(9226)が未起動だったため。MorningLogin(RunAtLoad)が9:41に9226を起動。09:42にkickstartで1回再実行。起動直後の高負荷(load 113)でPowerBIのエクスポートボタン待ちが1/4回目タイムアウト、スクリプト内の4回リトライ継続中。スクリプト変更なし。
Next: 失敗が続けば11:40のlaunchd枠で自動再試行。export_log.txtに「アップロード完了」が出れば回復。

## 2026-12-10T10:12+09:00 ラズパイ停止通知(healthchecks.io) 誤検知/一時断
Status: done
What: 通知は12/9 21:17頃(JST)。12/10 10:10時点でraspiはSSH(tailscale経由)応答、uptime 71日で再起動なし、eth0 UP、backlogのcronも09:40/10:00に実行済み、journalのwarning以上も該当時間帯なし。一時的な回線/LAN断で既に回復と判断。Macからの192.168.0.16へのpingは不達だが、これはMacが自宅LAN外(別セグメント/VPN)のため。
Next: 頻発するなら自宅回線/ルーターを確認。対応不要。

## 2026-12-10T12:40+09:00 Salesforce QBR DL(個人Mac) 18本未取得 要ユーザー対応
Status: done
What: 12/10 00:34〜03:16の9回とも pipeline_log に「SSOセッション切れを検知(myapps.dentsu.com)」。Salesforce用ブラウザ(d.co.jp, 9231)のSSO再ログインが必要。自動では突破不可。スクリプト変更なし・再実行なし(リトライしても回復しない仕様)。12/7にも同じSSO切れあり。
Next: ユーザーが d.co.jp ブラウザでSalesforceにログインし直す→次スロットで自動補完。確認は pipeline_log.txt に「SSOセッション切れ」が出なくなること。
