## 2026-09-29 — ラズパイ到着、セットアップ開始
Status: in progress
- Raspberry Pi Imager導入(brew cask)、SSH鍵 ~/.ssh/id_ed25519 作成
- 次: SD書込(ユーザー操作) → 初回起動 → SSH → Tailscale
## 2026-09-29 — SD書込完了
Status: in progress
- OS書込+cloud-init設定済み、SD取り出し済み。次: ユーザーが起動→ssh masaki@raspi.local→Tailscale
## 2026-09-29 — 起動確認・Tailscale導入
Status: in progress
- IP 192.168.0.16、更新済、Tailscale認証URL提示中
## 2026-09-29 — Tailscale exit node稼働
Status: in progress
- 100.96.219.107、exit node承認済。次: key expiry無効化、DHCP予約、AdGuard Home
## 2026-09-29 — HGWパスワード復旧
Status: in progress
- 過去セッションのラベル写真から初期Webパスワードを提示。次: DHCP予約
## 2026-09-29 — DHCP予約完了、AdGuard導入は許可待ち
Status: in progress
## 2026-09-29 — AdGuard Home稼働
Status: in progress
- 次: HGW DNS配布設定(ユーザー)、WOL中継、Uptime Kuma
## 2026-09-29 — HGWにDNS配布設定なし判明
Status: in progress
- 代替案をユーザーに提示中
## 2026-09-29 — 個人MacにTailscale導入中
Status: in progress
- GUIインストーラー起動、ユーザー操作待ち。次: ログイン→管理画面DNS設定→確認
## 2026-09-29 — 個人Mac Tailscale DNS経由の広告ブロック確認
Status: in progress
- 次: WOL中継、Uptime Kuma
## 2026-09-29 — iPhone Tailscale設定手順を案内
Status: in progress
- ユーザー外出中に設定予定。次: WOL対象機器の確認→WOL中継、Uptime Kuma
## 2026-09-29 — WOL中継構築
Status: in progress
- wol-http稼働、パケット検証済、Pi単独の実機起動は再テスト待ち。次: iPhoneショートカット、Uptime Kuma
## 2026-09-29 — WOL Pi単独起動を実機確認
Status: in progress
- シャットダウン→約75秒で起動。次: Uptime Kuma
## 2026-09-29 — Uptime Kuma稼働
Status: in progress
- 6監視、Teams通知テスト送信成功。残: ラズパイ自体の死活を外部から監視、Macジョブ監視
## 2026-09-29 — 常時自動化の置き場+外部見張り着手
Status: in progress
- Pi: rclone 1.60, python3-truststore導入、RSS取得OK。rclone Dropbox認証待ち、healthchecks.io登録待ち
## 2026-09-29 — 方針確定
Status: in progress
- web_tips移設・Macジョブ見張りは中止。healthchecks.ioのURL待ち
## 2026-09-30 — healthchecks.io稼働
Status: in progress
- 合図送信OK、停止/復旧通知のTeams着信をユーザー確認待ち
## 2026-09-30 — healthchecks Teams通知修正
Status: done
- Test!着信OK、本番経路再テスト実施。ラズパイ4用途(VPN/AdGuard/WOL/監視)+外部見張り完了。web_tips移設・Macジョブ見張りは中止
## 2026-09-30 — 追加用途の提案
Status: done
- healthchecks本番経路の停止/復旧通知着信をユーザー確認。追加用途候補(サブネットルーター/Ollamaオンデマンド起動/changedetection/Time Machine/回線速度記録)を提示
## 2026-09-30 — ゼロトラストとの比較を説明
Status: done
- Tailscale自体がゼロトラスト型である点、強化策(ACL最小権限/2FA/Tailnet Lock)を説明
## 2026-09-30 — 現状運用で確定
Status: done
- ACL等の強化・追加用途は見送り。ラズパイセットアップ一式完了
## 2026-10-04 — 海外での使い方を再案内
Status: done
- Exit Node手順を回答
## 2026-10-04 — Exit Nodeの仕組みを説明
Status: done
## 2026-10-04 — Fire TV StickでのTailscale利用手順を案内
Status: done
- Appstore掲載は未確認のため、無い場合はDownloader経由のAPK導入を併記
## 2026-10-06 — Fire TV開発者オプション表示方法を案内
Status: done
## 2026-10-07 — HDY定点観測のラズパイ移設可否を回答
Status: done
- 公開情報系は技術的に可、ただし出力先(Dropbox/aicon OneDrive)に届かない・社内認証系は不可・会社データを私物機器で扱う懸念→全面移設は非推奨。代替: 会社Macの収集ジョブからhealthchecks.ioへ合図→止まったらTeams通知、を提案
## 2026-10-07 — ラズパイ一般用途の提案
Status: done
- HDY定点観測は保留(ユーザー判断)。一般用途の候補一覧を提示
## 2026-11-08 — ラズパイNAS化の相談（ペンディング）
Status: pending
- 目的: 写真バックアップHDDをLightroomから参照できるようにしたい（編集はSSDにコピーして実施、AmazonPhotosにも別バックアップあり）。
- 個人WindowsのUSB HDD（ハブ1つに全部）: L Photo_-2019 7.4TB(空113GB) / M Photo_2019-2021 5.6TB(108GB,MBR) / N Photo_2021-2022 7.4TB(529GB) / O Photo_2022-2024 7.4TB(55GB) / P Photo_2024-2026 7.4TB(36GB) / Q Photo_2026- 7.4TB(空6.9TB) / T IO-Data_1TB(157GB,MBR)。写真用6台で使用約34TB、全台Healthy。Cドライブ空き21GBのみ。
- ユーザー方針: スマートプラグは買わない／常時接続は不要。→ 本命案=WindowsをNASサーバー化（必要時だけWOL起動、win_power.shで停止）。ドライブ文字が変わらずLightroomの再リンク不要。Pi直結案（電源ハブ・6台）は負担大で見送り寄り。
- 提案した設定（未実施・許可待ち）: SMB共有（LAN+Tailscaleのみ、専用ユーザー、既定は読み取り専用）、無人30分で自動シャットダウン、起動/停止1コマンド化。確認事項: 1)Windows設定変更の許可 2)読み取り専用で足りるか 3)参照端末（Mac/iPhone/Windows）。
- ユーザーが「少し考える」と保留。Windowsは調査のためWOLで起動したまま（要停止確認）。

## 2026-11-26 — 自宅VPNでLINE受信不可の原因調査
Status: open
- 実施: 読み取り調査のみ(ラズパイ/AdGuardログ/UPnP)。設定変更なし。詳細は home_network_setup の 2026-11-26 項。
- 残: HGWの53番公開の確認と停止(本人) → accept_ra=2 適用(許可待ち) → LINE受信の実機確認。

## 2026-11-26 追記 — 症状はiPhone・自宅内でも発生
Status: open
- 外部DNS利用(9/29〜11/26): 446件/234IP/応答約300KB、スキャナ中心で大量悪用なし。
- iPhoneは10/2からほぼ毎日exit node経由でLINEを利用→IPv6欠落(9/29から)だけでは「最近の不調」を説明しきれない。Pi の tailscaled は11/10に再起動。症状の開始時期を確認中。
- ルーター確認: 個人Macで専用Chrome(port 9333、profile=scratchpad/hgwprofile)を開き本人ログイン待ち。9/26の会話記録(947f0fdf)は残っておらずラベル写真は取得不可。確認後このChromeは閉じてprofileを削除。

## 2026-11-26 追記2 — ルーター確認済み
Status: open
- 許可待ち: ①ラズパイ accept_ra=2 適用→LINE実機テスト ②HGWの「UDP any→192.168.0.255」削除。
- ルーター確認用Chrome(port 9333、profile=scratchpad/hgwprofile)は開いたまま。作業後にログアウト・終了・profile削除。

## 2026-11-26 追記3 — 修正2件を適用
Status: open
- 実施済: accept_ra=2適用・IPv6確認 / HGWルール削除+保存 / HGWログアウト・専用Chrome終了・profile削除。
- 残: iPhoneでLINE実機テスト(本人)。直らなければExit Nodeなし+Tailscaleオンで切り分け、MTU、AdGuard DNSを調査。後日querylogで外部からの問合せが0件のままか確認。

## 2026-11-26 追記4 — 様子見
Status: open
- テストを頼める相手がいないため、本人が普段使いで様子見。再発したらExit Nodeなし(Tailscaleオン)で読めるか確認して切り分け。外部DNS問合せ0件の再確認も未。

## 2026-11-26 追記5 — LINE受信は回復とみてクローズ
Status: done
- 本人報告: 広告系のLINEが多数届いたので多分問題ない。10:20時点でPiのIPv6維持、IPv6中継の通信増、外部DNS問合せ0件(10:05以降)。ルーター再起動後の保持は未確認。再発時はExit Nodeなし(Tailscaleオン)で切り分け。

## 2026-11-30 — Kuma Up通知の確認、IPv6再消失を発見
Status: open
- 06:23〜06:26のLAN瞬断。復旧後PiのIPv6が消失。許可待ち: accept_ra=2再適用+NM dispatcher追加。HGWのポートマッピング削除が残っているかは未確認。

## 2026-12-05 — ラズパイNAS化(Samba)完了
Status: done
- ラズパイにUSB HDD 6台(NTFS)を /srv/nas/<ラベル> に読み取り専用(ntfs3, fstab nofail)でマウント。Samba共有(共有名=ラベル、ユーザー masaki、読み取り専用、hosts allow=LAN+Tailscale のみ)。
- 接続: smb://192.168.0.16 または smb://100.96.219.107。Macから両経路で認証・一覧取得を確認。
- 未接続/未認識: Photo_2024-2026(P)。USB電源/ケーブル要確認。
- バックアップ: /etc/fstab.bak_nas, /etc/samba/smb.conf.bak_nas。Sambaパスワードは本人へ提示(変更は `sudo smbpasswd masaki`)。
- 未実施: 書き込み許可(NTFSはro)、Lightroomのフォルダ再リンク。

## 2026-12-05 — NAS共有の整備とAmazon Photosバックアップ追加
Status: open
- Sambaユーザーを maxakisan に変更(旧masaki削除)。Macにデスクトップショートカット「ラズパイNAS」+キーチェーン登録+LaunchAgent(com.maxakisan.mount-nas, ~/Library/Scripts/mount_nas.sh)で全共有を自動マウント。
- Amazon Photos: 画面操作(AX)ではファイル選択ダイアログの移動が確定せず断念。ユーザーが手動で各HDDの Photos フォルダをバックアップ追加。なお途中のキー入力が一部Chromeに入った可能性あり(本人に伝達済み)。
- 残: Photo_2024-2026 のUSB認識(ラズパイ側で未検出)→認識後、fstab/Samba共有/mount_nas.shは対応済み(共有はUUID追記が必要)。

## 2026-12-05 — Amazon Photosバックアップ進捗の確認(読み取りのみ)
Status: open
- 08:09時点: アプリは07:55起動。バックアップ対象5フォルダ(Photo_-2019/2019-2021/2021-2022/2022-2024/2026-)をスキャン済み。uploads.dbに88,724件(約4.6TB)が待機、完了0件。ファイル本体のアップロード通信は0(送信は数十KB/s、changes APIの1秒おきポーリングのみ)。
- 起動後14分、新フォルダ追加のたびにBackupUploaderWorkerが中断(Interrupt)されている。エラーはなし。
- 次: 追加を止めてしばらく放置しアップロードが始まるか確認(数時間後に再確認)。始まらなければアプリ再起動。変更は未実施。

## 2026-12-05 — AdGuardログ確認とSSH接続先の訂正
Status: done
- SSHは `ssh raspi`(~/.ssh/config、Tailscale、user masaki)で入れる。`pi@192.168.0.16` は誤り(LAN側known_hosts未登録でエラー)。
- AdGuard querylog(12/3 20:00〜12/5 08:08、約15万件)のamazon/amzn系6,273件でブロックは mads-fe.amazon.com(広告)2件のみ。Amazon Photosのバックアップ停滞の原因ではない。
- 注意: querylog.json は3.3GB。全件走査(python/find)は重く、Piの負荷が上がる。tailで末尾だけ読むこと。

## 2026-12-05 10:39 — Amazon Photos進捗再確認(読み取りのみ)
Status: open
- 待機532,310件/14.6TB(Photo_-2019 31.2万、2019-2021 7.9万、2021-2022 5.1万、2022-2024 9.1万)。完了0件、ファイル本体のアップロード通信0。10:24にスキャン完了(DeferUploads=True)。
- cdws .../changes を1.2秒おきに5,500回超(約2.5h)。ローカルcloud.dbのnodesは0件。エラーなし。
- 次の判断: アプリ再起動(本人確認)。現状のままでは進まない可能性が高い。

## 2026-12-05 14:09 — アプリ再起動後の確認と方針
Status: open
- 11:03にAmazon Photos再起動。14:09時点も完了0件・待機532,310件(14.6TB)・本体アップロード通信0。changes問合せは累計13,000回超。13:54に一時的なネットワークエラー(自動復旧)。
- ラズパイ(aarch64/Debian13/RAM1.8GB)ではAmazon Photos公式アプリは動かない(Mac/Windowsのみ)。rcloneも非対応。
- 本人判断: Macでの様子見を続ける。進まなければ、HDD直結の個人WindowsでAmazon Photosを動かす案(許可待ち)。

## 2026-12-05 16:41 — 再確認(変化なし)と方針訂正
Status: open
- 16:41時点も完了0件・待機532,310件。changes累計18,000回超、16:35にCloudDriveGetChangesWorker失敗(Network Error)。Mac側NAS6マウント維持、スリープなし。
- 本人情報: 個人Windowsでは過去にAmazon Photosがうまくいかなかったため、Macで実施中。Windows案は撤回(同様の原因の可能性あり)。Macで様子見継続。

## 2026-12-06 — Amazon Photos設定を1フォルダに絞って再起動
Status: open
- 12/5 21:47以降アプリは完全停止(件数不変、通信なし)。ユーザー指示で再起動し、バックアップ設定を「未バックアップの1フォルダ」だけに変更。
- 確認: amazon.co.jpのフォルダー画面(gmailブラウザ=個人。ユーザーがログイン)で、Photos/年フォルダは2001〜2024(2024は2024-02更新)。2025・2026はクラウドに無い → 未バックアップ候補=Photo_2026-の Photos/2026(ローカルでは~/nas_rw/Photos、ラズパイ側 /srv/nas/Photo_2026-)。
- 実施: アプリを停止(強制終了。launchd com.amazon.clouddrive が自動再起動するため bootout)、設定DB(schedules)を Photo_2026- の1件だけに(パスは /Users/maxakisan/nas_rw/Photos に変更)、uploads/upload_parts を全消去。旧データは ~/Library/Application Support/Amazon Cloud Drive_bak_20261206 に退避済み。アプリ起動(open)。
- 注意: com.amazon.clouddrive のlaunchd登録を bootout した。必要ならログイン項目から復帰。Macの Photo_2026- は /Volumes ではなく ~/nas_rw にマウントされている。
- 残: 起動後に、2026の待機件数と、アップロードが実際に進むかを確認。進めば順次、他のHDDを1つずつ追加。

## 2026-12-06 11:20 — Amazon Photos: イベント別9件に設定
Status: open
- ユーザー指示: クラウドは 20260528新入社員3班写真 までバックアップ済み。それ以降をイベント別フォルダで1件ずつ設定。
- 設定(schedules.dbに9行、パス /Users/maxakisan/nas_rw/Photos/2026/<イベント>): 20260913オペラ寄席動画撮影 / 20260913オペラ寄席霞町 / 20260917モンゴル / 20261001ホーチミン落語 / 20261010TokyoLeaves撮影 / 20261011齋藤友紀さん_みなと区民まつり / 20261101ラッピング山手線撮影用 / 20261101リセオの昔の写真_村石至 / 20261204オペラ寄席動画撮影。20260403は5/28前なので除外。
- 11:20時点: 待機4,124件(268GB)、完了0、本体送信0。起動直後。
- 確認残: アップロードが始まるか/クラウド上の保存先が Photos/2026/<イベント> か(別の場所になっていないか)。進めば未接続の Photo_2024-2026(5/28前後の分)や他HDDを追加。

## 2026-12-06 — Photo_2024-2026 未認識の調査
Status: open
- ラズパイ側: USB大容量6台(sda〜sdf)のみ認識。Photo_2024-2026はlsusb/lsblk/dmesgのどこにも出ず、USBハブの空きポート(2-2.4の1・2、2-2.4.4の1・2・4、USB2側の各ポート)も全て「not attached」=接続自体を検知していない。起動(12/5 07:06)以降ドライブ関連のエラーなし。電源(throttled=0xe0000は温度/周波数のみ、低電圧なし)。
- 判断: ソフトの問題ではなく、ケーブル/ポート/HDD側USBブリッジ(電源ランプだけ点灯)の可能性が高い。次: 本人にケーブルを挿し直し/別ポート(ラズパイ本体のUSB3直結など)で試してもらい、その間 dmesg を監視。

## 2026-12-06 11:30 — USB挿し直し後の確認とAmazon Photos進捗
Status: open
- Photo_2024-2026は挿し直し後も未認識(lsusb/lsblkに出ず)。さらに挿し直し作業中に Photo_-2019(sda, 11:25切断)と Photo_2021-2022(sdc, 11:29切断)が外れ、/srv/nas の該当2マウントはInput/output error(stale)。現在認識=sdb(Photo_2026-)/sdd(2022-2024)/sde(2019-2021)/sdf(IO-Data)の4台。
- Amazon Photos(イベント別9件): 待機7,718件(414GB)に増加(スキャン継続)、完了0・エラー0、本体送信ほぼ0(13KiB)。cloud.db nodes=250件(フォルダ作成は進行?)。起動11:18。
- 次: 本人にケーブル確認依頼。切断2台は再接続後 mount -a で復旧(許可待ち)。Amazon Photosは数十分後に再確認。

## 2026-12-06 11:45 — Amazon Photos設定を Photos/2026 の1件に戻す
Status: open
- 本人指摘: クラウド側の構造(Photos/2026/<イベント>)のため、イベント別でなく Photos/2026 自体を選ぶ。
- 実施: アプリ停止(launchd bootout)、DB退避(~/Library/Application Support/Amazon Cloud Drive_bak_20261206_events9)、schedulesを /Users/maxakisan/nas_rw/Photos/2026 の1件に、uploads全消去、アプリ再起動。destination_node_idは UecYh1TFRrCeJo-kvCln6Q(旧 nk08QvgOT7SvaYzMTA4c2Q)に変わっていた→保存先が Photos/2026 か要確認。
- 11:45直後: 待機990件(56GB)=スキャン途中。5/28までの分が重複判定されるか確認残。
- 旧Photo_2021-2022は sdg で再認識・再マウント済み。Photo_-2019, Photo_2024-2026は未認識。

## 2026-12-06 12:00 — Amazon Photos: テスト1件(イベント単位)+正しい保存先
Status: open
- 本人指示: 試験として1イベントだけ。バックアップ元=イベントフォルダ、バックアップ先=クラウドの Photos/2026(ID UecYh1TFRrCeJo-kvCln6Q。web確認: 中に20260105GBC初詣… 等のイベントフォルダがある=正しい2026)。以前のnk08Qv…はルート(誤り)。
- 設定: schedules 1件 = /Users/maxakisan/nas_rw/Photos/2026/20260913オペラ寄席霞町(15ファイル、ARW)→ dest UecYh…。uploads全消去・再起動。注意: 「霞」の字は端末入力だと別字になりやすい。DB内のコードポイントで照合済み。
- 結果: スキャン完了(エラー0)だが uploads=0件。既にクラウドにあると判定されたか、未キュー化かは未確定。次: クラウド側にこのイベントが有るか確認(webのフォルダ一覧は遅延読み込みで途中まで)。

## 2026-12-06 午後 — Amazon Photos: ブラウザ(gmailブラウザ)から手動アップロード成功
Status: open
- Web検索: 同症状・NAS(SMB)直バックアップの公式情報や解決報告なし。アプリは0件待機のまま(SMB元の疑い)。
- 本人指示でWeb版を試行: クラウド Photos/2026(ID UecYh1TFRrCeJo-kvCln6Q)に「20260913オペラ寄席霞町」を作成し、ARW 14ファイル(約1GB)をアップロード→「14個の項目をアップロードしました」。方法: Playwright(CDP)で input[type=file] へ DOM.setFileInputFiles(50MB超はset_input_filesが不可、CDP直指定で回避)。サブフォルダ Output2100 は未アップロード。
- 次: 本人確認のうえ他イベントを同方法で。アプリ側の設定(schedules1件)は残置。

## 2026-12-06 13:05 — Amazon Photosをアプリ中止→ブラウザ(gmailブラウザCDP)で1イベントずつバックアップ
Status: open
- 方針(本人): アプリはやめ、ブラウザでバックアップ。サブフォルダも含め全部、1イベントずつ。アプリ停止済み(launchd bootout、schedules1件は残置)。
- 訂正: 先の「フォルダに上がった」は誤り。汎用inputへの投入はライブラリ全体に入りフォルダは空。正しい入口は 追加→写真をアップロード→ダイアログ「このフォルダーにアップロードして追加」(空フォルダは「写真を追加する」)。
- 既にアカウントにある同一ファイルは「0個」でフォルダに入らない(重複)。対象=霞町のARW14(ライブラリのみ)+Output2100のjpg3(イベント直下に入ってしまった。サブフォルダOutput2100は空で作成済)。最後に「移動」等で処理要。
- スクリプト: .claude-sync/Scripts/amazon_photos_web/upload.py(`python3 -I upload.py '#<日付8桁><連番>'`、クラウド側ファイル名で照合し未アップ分のみ、サブフォルダ再帰、対象外拡張子(.wav/.drp/.xml/.psd等)はスキップしログ)。ログ ~/amazon_photos_web_upload.log。
- 13:02〜バックグラウンド実行中: ホーチミン落語 → ラッピング山手線。以降 リセオ/TokyoLeaves/齋藤/0913動画(154GB)/1204動画(105GB)/モンゴル(310GB)。

## 2026-12-06 13:18 — Amazon Photosブラウザバックアップ進捗確認
Status: open
- 前回の「止まっている疑い」は誤判定。80件(5.4GB)で約14分かかる仕様で、13:17に1バッチ目完了(「80個の項目をアップロードしました」)、2バッチ目(80件5.37GB)開始。プロセスは正常に継続中。
- ログ更新間隔が長いのは正常。通信量カウンタ(en0)では判断しない。ログの「結果表示」行で進捗を見る。

## 2026-12-06 13:53 — Amazon Photosアップロードを外出のため一時停止
Status: open
- upload.pyを停止(本人の外出)。再開は `cd .claude-sync/Scripts/amazon_photos_web && python3 -I upload.py '#20261001' '#20261101' ...`。クラウド側ファイル名で未アップ分のみ照合するので再実行で重複しない。
- 停止時点: ホーチミン落語は2バッチ目(80件)が途中。ブラウザ側のアップロードは継続している可能性あり、再開前にタブとログで確認。

## 2026-12-07 05:59 — Amazon Photosアップロードをlaunchd化して再開
Status: open
- Claudeセッション終了でバックグラウンド実行が止まっていた(01:04開始後ログ更新なし)。launchd job `com.maxakisan.amazonphotos.upload`(launchctl submit)で `Scripts/amazon_photos_web/run_upload.sh` を起動。NAS切断時は再マウント、異常終了は最大6回再試行。
- 停止: `launchctl remove com.maxakisan.amazonphotos.upload`。ログ ~/amazon_photos_web_upload.log、stderr ~/amazon_photos_web_launchd.err。
- NASは /Volumes/Photo_2026- (upload.pyは ~/nas_rw が無ければこちらを使う)。
- 未解決: ホーチミン落語176件中98件のみクラウド済。残り78件は「0個アップロード」(重複扱いの疑い)。今回も入らなければライブラリ→フォルダ追加方式へ切替(要相談)。

## 2026-12-07 07:36 — ホーチミン落語は完了、ラズパイ直接アップロードの調査
Status: open
- ホーチミン落語は全件入っていた(フォルダ177=176ファイル+Output2100、Output2100=66/66)。「未78/未20」「0個アップロード」は、listing()が仮想スクロールで過小に数えるスクリプト側の誤判定。upload.pyにフォルダ上部の項目数での完了判定(header_count)を追加し、launchdジョブを入れ直し。
- 本人の狙い: 個人Macは持ち運ぶので、Mac不在でもラズパイから直接Amazon Photosへ上げたい。調査を承認済み。
- 調査結果(アップロード中のページを読み取り専用で観察、アカウント変更なし): アップロードは POST https://upload-photos.amazon.co.jp/v2/upload?conflictResolution=&fileSize=&name=&parentNodeId= を1ファイル1リクエスト。独自ヘッダは x-amz-clouddrive-appid と x-amzn-file-md5 のみ(ファイルMD5)。サムネ等はthumbnails-photos.amazon.co.jp。認証は cookie(詳細は次の観察で確認)。
- 未確認: cookieの種類と有効期間、本文形式、大容量(60MB超のARW、動画)の分割有無、規約上の可否、ラズパイ回線の上り速度。

## 2026-12-07 07:37 — ラズパイ直接アップロード調査の結論
Status: open
- 応答201。本文は application/x-www-form-urlencoded(ファイル生バイトと推定、未確認)。conflictResolution=RENAME(同名は別名保存の指定。同一内容はサーバー側で重複扱い=0個になる挙動を確認済み)。appidは amzn1.application.<32桁>(公開値)。
- 認証cookie(gmailブラウザ)の有効期間: at-acbjp / sess-at-acbjp / sst-acbjp / session-token ほぼ364〜400日。短期の更新は不要そう。
- 判断: 実現性は高め。次は試作=ラズパイから小さな既存ファイル1件を送って201/重複を確認(アカウントに増えない)。cookieはgmailブラウザからCDPで取得、値はログに出さない。規約上の扱い・ラズパイ上り速度・大容量(ARW60MB超/動画)の可否は未確認。

## 2026-12-07 12:49 — ラズパイ直接アップロード試作1: 認証OK
Status: open
- Macのgmailブラウザ(CDP)からamazon.co.jpのcookieを取り、ラズパイ `~/.config/amazon_photos/cookie.txt`(600)に保存(値は出力しない)。
- ラズパイ(ssh raspi)から curl で POST upload-photos.amazon.co.jp/v2/upload(既存のホーチミン IMG_1104.HEIC 1.6MB、parentNodeId=21Lp_gcwQ6-2D1lPUNmyfQ、conflictResolution=RENAME、ヘッダ=cookie/appid/x-amzn-file-md5/Content-Type urlencoded/Origin/Referer/UA)→ HTTP 409 DuplicatesConflictError(同MD5が既存ノードにある)。認証とリクエスト形式はサーバーに通った。アカウントは変化なし。
- 未確認: 新規ファイルの実アップロード成功(201)・本文形式の最終確認、大容量ARW/動画、上り速度、規約。次の試作=未アップのイベント(リセオ等)の小ファイル1件で201を確認→問題なければラズパイ常駐スクリプト化(NAS直読み・cookie切れ検知でTeams通知)。
- Mac経由のlaunchdジョブ(com.maxakisan.amazonphotos.upload)は並行して継続中。

## 2026-12-07 13:05 — ラズパイ直接アップロード試作2: 新規ファイルで201確認
Status: open
- リセオの昔の写真(`20261101リセオの昔の写真_村石至`)のクラウドフォルダを新規作成(Photos/2026配下、node=53pyxYKGSWCbc772W6yYTw)。Output/A5_03280.jpg(6.3MB)をラズパイ(ssh raspi, NAS直読み /srv/nas/Photo_2026-/...)から curl POST → **HTTP 201**(node id 8vt8_w27RJiw507ONdsLeA)。上り約2.6MB/s(約21Mbps)。
- 落とし穴: `x-amz-clouddrive-appid` は **base64形(パディング`=`なし)** `YW16bjEu...YmY` をそのまま送る(`amzn1.application.…`の生文字列は401)。cookieは `ctx.cookies(['https://upload-photos.amazon.co.jp/v2/upload'])` で取った1922字(全amazon.co.jp cookieの2441字は不可)。
- このファイルはリセオフォルダに入った1件目。残りはMac側 upload.py(`#20261101`系)かラズパイ常駐スクリプトで続き。
- 未確認: 大容量ARW(60MB超)・動画、規約、cookie切れ検知。次=ラズパイ常駐スクリプト化(NAS直読み、cookie切れでTeams通知)。cookieは `~/.config/amazon_photos/cookie.txt`(600)。

## 2026-12-07 13:15 — ラズパイ直接アップロード試作3: 66MB ARWも201
Status: open
- リセオフォルダへ A5_03280.ARW(66.2MB)をラズパイから単発POST → HTTP 201、13.4秒(約4.9MB/s)。分割不要。
- 未確認: 動画(数GB級)、規約、cookie切れ検知。次=ラズパイ常駐スクリプト化。

## 2026-12-07 13:20 — ラズパイ常駐アップロード稼働開始(画像のみ・動画は送らない=本人指示)
Status: open
- スクリプト: `Scripts/amazon_photos_web/raspi_upload.py`(ラズパイ ~/bin/ にも配置)。NAS /srv/nas/Photo_2026-/Photos/2026 を直読み→クラウド Photos/2026/<イベント>/(サブフォルダ再帰)へ。画像拡張子のみ。クラウド側ファイル名で未アップ分だけ送信、409は重複扱い。フォルダ作成/一覧は www.amazon.co.jp/drive/v1/nodes(POST/children、cookie_drive.txt + x-amzn-sessionid=session-id cookie)。直近5分以内更新のファイルは見送り。
- 起動: ラズパイcron `7 * * * *`(毎時7分、全イベント。flockで多重起動防止)。ログ ~/.local/state/amazon_photos/upload.log、状態 status.json(state: running/idle/auth_error/error)。dry-run: `--dry-run`。
- cookie更新: 個人Macで `python3 -I Scripts/amazon_photos_web/raspi_cookie_refresh.py`(gmailブラウザ→ラズパイ cookie.txt/cookie_drive.txt)。有効期間は約1年。切れると status=auth_error で停止。Teams通知はラズパイに TEAMS_WEBHOOK_URL が無いため未接続(要判断: URLをラズパイへ置くか、Mac側でstatus監視)。
- リセオ(20261101リセオの昔の写真_村石至)を実行中: 67件(ARW約66-70MB、約10-15秒/件)。
- Mac側 launchd job(com.maxakisan.amazonphotos.upload)は並行継続中。ラズパイ移行が安定したら停止を相談。

## 2026-12-07 13:25 — Mac launchdジョブ停止・ラズパイへTeams URL設定
Status: open
- `com.maxakisan.amazonphotos.upload` を `launchctl remove` で停止(以後のアップロードはラズパイcronのみ)。再開が要るときは run_upload.sh を launchctl submit。
- TEAMS_WEBHOOK_URL をラズパイ `~/.zshenv`(600)に設定(値は非表示)。raspi_upload.py は cookie切れ時に環境変数→無ければ ~/.zshenv から読んで通知(cronは環境変数を引き継がないため)。
- 次: リセオ完了確認、cookie切れ通知の疎通は未テスト。

## 2026-12-07 13:35 — リセオ完了確認・Teams疎通テスト
Status: done
- リセオ(20261101リセオの昔の写真_村石至): ラズパイ upload.log で `=== 完了 {ok:66, dup:1, fail:0, todo:0, skip_new:0}`(13:25:08)。status=idle。計67件、失敗なし。
- Teams疎通: ラズパイ ~/.zshenv から URL を読み、cookie切れ通知と同じ経路で `[INFO] Photosラズパイ: 通知テスト` を送信 → HTTP 202。URL取得OK。
- 注意: raspi_upload.py の notify_auth は共通送信口(teams_notify)を使わず直curlで `[ERROR] Photosラズパイ: cookie切れ`(件名はNOTIFY_RULESの28字以内に収まる)。ERROR は自動修復キュー対象にならない経路(直curl)なので、人の対応(raspi_cookie_refresh.py)が要る旨を本文に足すのが次の改善候補。

## 2026-12-07 13:45 — Teams通知が空欄だった件を修正
Status: done
- 原因: Teams webhook(Power Automate)は `{"title","message"}` 形式。raspi_upload.py の notify_auth は `{"text"}` で送っていたため本文が空欄になった。テストも同形式だったので空欄。
- 修正: notify_auth を title=`[ERROR] Photos常駐: cookie切れ` / message=詳細+対処(raspi_cookie_refresh.py実行) に変更、UTF-8送信。Mac側とラズパイ ~/bin に反映済み。
- 再テストで notify_auth を直接呼び、`[ERROR]` 件名のテスト通知を1通送信(対応不要)。教訓: webhookの形式は teams_notify.py(_post)に合わせる。

## 2026-12-07 14:30 — 毎時07分の進捗報告をWebhookに追加
Status: done
- 仕様(本人指示): 毎時07分、アップロード中なら1時間に1回 [INFO] 「Photos常駐: 完了/全体件」を報告。アップ対象があるのに止まっている場合は [WARN]。作業が無いとき(idleで残り無し)は報告しない。auth_errorは raspi_upload.py 側で通知済みなので重複させない。
- 実装: `Scripts/amazon_photos_web/raspi_report.py`(ラズパイ ~/bin、cron `7 * * * *`、45秒待ってstatus.jsonを読む)。raspi_upload.py に precount を追加(開始時に全体/未アップ件数を数え status.json の total/pending_start/remaining に保存、フォルダは作らない)。WARN条件: runningで更新30分超 or プロセス無し/state=error/idleで失敗が残る。送信形式は {title,message}。
- 現状: 14:07開始の実行は旧版で動作中(total無し)。新しい件数表示は次回実行から。precountをdry的に確認: 全体10,690件/未アップ8,991件(モンゴル5,548、夜おかし会1,550 など)。ARW約66MB・約12秒/件なら未アップ全部で約1日。
- ログ: ~/.local/state/amazon_photos/report.out。テスト送信1通(旧status、件数なし表示)。

## 2026-12-07 19:20 — 進捗報告を全体何件中何件・%・残り時間つきに改良
Status: done
- 指摘: 「今回送信」が累計か1時間分か不明で、全体に対する進捗と残り時間が分からない。
- 対応: raspi_report.py が毎回クラウドの実態から全体/未アップを数え(precount)、件名=`[INFO] Photos常駐: 30% 残りX時間`(28字以内)、本文=進捗 N/全体件・%・残り件数・完了見込み・この1時間の増分。速度は前回報告(10分超前)との差、無ければ現在の実行の平均。「今回」は現在の実行の累計と明記。状態は ~/.local/state/amazon_photos/report_state.json。

## 2026-12-08 10:20 — 進捗報告: 残り時間をデータ量ベースに、いま処理中フォルダを表示
Status: done
- 指摘: 残り時間は件数でなく残りデータ量で計算すべき。いまどのフォルダを何件やっているか分からない。
- 対応(raspi_report.py/raspi_upload.py precount): 残り時間=残りバイト÷速度(前回報告との差分バイト/秒、無ければ現在の実行のログから送信MB合計/経過)。本文に「残りGB/全体GB」「いま: <イベント>(このフォルダN件中残りM件・GB)」「この後: …」を追加。いまのイベントは last_upload の所在から判定。
- 重複(409=dup)扱いのファイルはクラウドのフォルダに現れず永遠に残りに数えられていたため、upload.log の `dup 名前` を除外(件数・バイトとも)。
- 時点: 全体10,690件・551.7GB、完了9,530件(89%)、残り1,160件・50.3GB(夜おかし会)、約2.6時間。

## 2026-12-08 11:00 — 重複(409)扱い764件: 再送停止と所在調査
Status: done
- raspi_upload.py: 重複判定済みを `~/.local/state/amazon_photos/dup_seen.json`(NAS相対パス→サイズ)に記録し次回から送らない。precountも除外。既存764件(山手線746/霞町17/リセオ1)をログから初期登録。実行中の旧プロセスは旧コードのため、次の毎時実行から有効。
- 所在調査(raspi_find_dups.py、名前+サイズで検索、結果 dup_locations.json): 山手線746=同名クラウドフォルダ直下714+Output 29+他イベント(2023三上ナミ2、2025 GBCプロフィール1)。霞町17=Pictures/Web 14+霞町フォルダ3。リセオ1=リセオフォルダ内。全件アカウント内に実在、欠落なし。
- 山手線はクラウド側で Output サブフォルダに入らず親フォルダ直下にある(NASと構造が違うだけ)。

## 2026-12-08 12:30 — cookie切れでアップ停止(Amazonログアウト)
Status: open
- 11:08:51 に401(CDS UnauthorizedAccess)でアップ停止、12:07も401。進捗報告は auth_error 時は送らない仕様のため12:07報告なし。11:08の通知は旧コード(12-07起動の長時間プロセス)が `{"text"}` 形式で送ったため空欄だった(12:07は新形式)。
- 原因: gmailブラウザ(9227)のAmazon(amazon.co.jp)がログアウト(reloadで ap/signin に飛ぶ)。cookie再取得しても401。約21時間で失効=「約1年」は誤りだった。
- 次: 本人が gmailブラウザでAmazonにログイン → raspi_cookie_refresh.py 実行 → 次の毎時07分で再開(すぐ再開なら `ssh raspi 'python3 ~/bin/raspi_upload.py'`)。要検討: セッションを保つ方法(定期reload/keep-alive)、失効時の通知文に「ログインが必要」を明記。

## 2026-12-08 12:30 — ログイン後に再開
Status: open
- 本人がgmailブラウザでAmazonへ再ログイン→raspi_cookie_refresh.py でcookie更新→drive OK→raspi_upload.py を手動起動(12:26開始、全13イベント)。夜おかし会の続きから再開。次の毎時07分の進捗報告も通常どおり。
- 未対応: セッション維持(keep-alive)と、cookie切れ通知への「Amazonログイン要」明記。

## 2026-12-08 12:35 — 再開後の進捗確認 + セッション維持(keep-alive)導入 + 通知文「Amazon要ログイン」
Status: done
- 進捗: 12:26再開、未アップ871件(全体10,690件)から継続中、cookie頻繁更新後もアップ継続(ok連続、約12秒/件)。
- keep-alive: `Scripts/amazon_photos_web/raspi_keepalive.py`(個人Mac launchd `com.maxakisan.amazonphotos.keepalive`、30分ごと+ロード時)。gmailブラウザ(9227)のcookie jarでdrive API+`/photos/all` を叩く(タブを開かない=フォーカス非奪取)。ページ取得のたびに session-token が更新されるので、更新後cookieをラズパイ ~/.config/amazon_photos/ へ同期(csm-hit/cwr_*は変化判定から除外)。ログアウト(401/サインイン遷移)を検知したら Teams `[WARN] Photos常駐: Amazonのログインが必要`(6時間に1回まで)。ログインし直せば次回で自動復旧・同期し `[INFO] Amazonログイン復旧`。ログ ~/Library/Logs/amazon_photos_keepalive.log、状態 ~/.local/state/amazon_photos_keepalive.json。
- ラズパイ側 raspi_upload.py の cookie切れ通知: 件名 `[ERROR] Photos常駐: Amazon要ログイン`、本文に手順(gmailブラウザでAmazonログイン→refresh、keep-alive稼働中なら30分以内に自動同期)。ラズパイ ~/bin に配置済み(実行中プロセスは次回cron起動から有効)。
- 注意: 失効が「アイドル」か「絶対期限(約21h)」かは未確定。keep-alive後も落ちるなら絶対期限=定期的な再ログインが必要。Macがスリープ/ブラウザ9227停止中はkeep-aliveも止まる。

## 2026-12-08 14:45 — 完了通知の追加 + 全NASボリュームの未アップ総点検
Status: open
- 事実: 12-08 12:26開始の実行は14:19:36に完了(成功871/失敗0、全10,690件未アップ0)。完了通知が無く、止まったと誤解された(指摘)。
- 対応: raspi_upload.py に notify()/notify_done() を追加。実行で1件でも送った/失敗したときだけ `[DONE] Photos常駐: 完了 N件`(失敗ありは `[WARN]`)、予期せぬエラーは `[ERROR] Photos常駐: アップ失敗` を送る。作業の無い毎時実行では送らない。ラズパイ ~/bin 配置・テスト送信済み。
- 総点検: `Scripts/amazon_photos_web/raspi_crawl_check.py`(読み取り専用、アップ/フォルダ作成なし)。NAS Photo_*/Photos/<フォルダ> を Amazon Photos/Photos/<同名> と名前+位置で突合。出力 ~/.local/state/amazon_photos/crawl_check.log / crawl_result.json。14:37開始、ラズパイでnohup実行中。結果は完了後に確認。

## 2026-12-08 15:00 — 新規保存の自動アップ間隔を10分ごとに
Status: done
- 質問: NASに保存すると自動でアップが始まるか → 対象は Photo_2026-/Photos/2026 配下のみ。従来は毎時07分に走査。本人指示で、ラズパイcron の raspi_upload.py を `7,17,27,37,47,57 * * * *`(10分ごと)に変更(raspi_report は毎時07分のまま)。保存から最大約15分(直近5分更新は見送り+10分周期)で開始。多重起動はflockで防止。作業が無い回は無通知。
- 範囲外: 他ボリューム(Photo_2024-2026等)・2027年以降の新年フォルダは常駐対象外(総点検の結果次第で対象拡張を相談)。

## 2026-12-08 15:10 — 年フォルダ(2027年〜)の自動追加
Status: done
- 本人指示: フォルダ構造(Photos/<西暦>/<イベント>/...)は今後も同じ。2027年のフォルダができたら自動で対象にする。
- 実装: raspi_upload.py に BASE=/srv/nas/Photo_2026-/Photos、MIN_YEAR=2026、year_targets()。Photos直下の4桁の西暦フォルダ(2026以上・画像あり)を毎回走査し、クラウド Photos/<西暦> が無ければ自動作成して同じ構造でアップ。重複記録キーは rel_key()(2026は従来どおり年フォルダからの相対、2027以降は西暦から)。raspi_report.py も同じ year_targets で全年を集計。ラズパイ ~/bin 配置済み。
- 検証: dry-run(2026のみ、全10,690件・未アップ0)、一時ディレクトリで2027/2025を模擬し year_targets が2027のみを返すこと。
- 範囲: Photo_2026- ボリュームのみ。別ボリューム(次の外付けHDD等)に変わる場合は BASE を要変更。総点検(raspi_crawl_check)は別途実行中。

## 2026-12-08 16:25 — 総点検(raspi_crawl_check)完了
Status: open
- 14:37〜16:21。全NAS 646,270枚(画像)のうち クラウドに無い名前 27,955件・779.6GB。結果 ラズパイ ~/.local/state/amazon_photos/crawl_result.json(missing=相対パス+サイズ全件)。
- 大きい順: Photo_2024-2026/2026 9,933件398.6GB、/2025 2,340件134.3GB、Photo_-2019/2018 2,601件79.6GB、Photo_2021-2022/2022 1,292件46.2GB、Photo_2026-/2026 764件44.6GB(=既知の重複409扱い764件で実在確認済み、実質0)、Photo_2024-2026/2024 478件21.4GB。クラウドにフォルダが無い: Photo_-2019/その他2,454件・ポートレート136件。拡張子: jpg 11,465 / arw 10,134 / dng 4,587 / cr2 1,378 ほか。
- 次: 本人判断(どのフォルダをアップするか。名前変更・移動による見かけ上の未アップの抜き取り確認が先)。

## 2026-12-08 17:00 — 未アップ27,955件の抜き取り確認(クラウド全体を名前+サイズで検索)
Status: open
- 方法: crawl_result.json の missing から主要フォルダごとに計198件を無作為抽出し、クラウド全体を同名検索(読み取りのみ)。スクリプト `/private/tmp/.../scratchpad/sample_check.py`(ラズパイ /tmp/sample_check.py、出力 /tmp/sample_out.txt)。
- 結果: A 同名同サイズがクラウドの別位置に有=121(61%) / B 同名でサイズ違い=20 / C 拡張子or大小文字違いで有=8 / D クラウドに無し=41 / E 検索不可(先頭「-」の名前)=8。
- 見かけ上の未アップ(ほぼAのみ): Photo_2024-2026/2025(15/15)、2021-2022/2022(15/15)、2022-2024/2023・2024、2021、-2019/2009〜2015・ポートレート・その他(多くA)。クラウドのフォルダ名・階層がNASと違うだけ。
- 本当に無い: Photo_2024-2026/2026(15件中 A1/B7/C3/D4。B=別撮影の同番号、D=20260815写真部吉祥寺など)、-2019/2016(8/8 D バイカル湖)、-2019/2019(7/8 D 江ノ島夜)、2019-2021/2020・2021のdng、-2019/2018(B中心)。
- 除外候補: Lightroom Smart Previews(.lrdata内の画像、2024-2026/Lightroom 全件D、2017 179999日常スナップも)。
- 次: 本人判断。送るなら 2026年分(Photo_2024-2026/2026)から。

## 2026-12-08 21:40 — 全件突合の結果(未アップ27,955件の仕分け)
Status: open
- 方法: クラウドPhotos配下を全走査(Lightroom/.lrdata除外、5,520フォルダ・705,294ファイル、約1時間)し、名前(小文字)+サイズで突合。スクリプト ラズパイ /tmp/full_match.py(コピー scratchpad/full_match.py)、結果 ラズパイ ~/.local/state/amazon_photos/full_match.json(rows=[相対パス,サイズ,A/B/C/D,クラウド側パス])。
- 仕分け: A 同名同サイズが別位置に有=10,891(309.7GB、アップ済み) / B 同名でサイズ違い=9,142(430.5GB) / C 拡張子違いで有=771(5.7GB) / D クラウドに無し=2,702(29.9GB) / D除外(.lrdata・Lightroom)=4,449(3.8GB)。
- 送付候補(B+D、lrdata除外)=11,844件・460.3GB。内訳: Photo_2024-2026/2026 8,921件382.8GB(B7,399/D1,522) 、-2019/2018 1,611件62.0GB(ほぼB=CR2連番の再利用) 、-2019/2019 432件8.0GB 、-2019/その他 567件 、2024 122件 ほか小口。
- 注意: 全B=別写真の想定は抜き取り(2026年・2018年)のみで確認。実送付前に2026年分Bを数件ビューで確認する余地あり。
- 次: 本人判断(送る範囲と順番)。

## 2026-12-08 21:55 — 未アップ候補(B+D 11,844件・460.3GB)の送信開始
Status: open
- 本人指示「候補全部やって」。`Scripts/amazon_photos_web/raspi_upload_backlog.py`(ラズパイ ~/bin、nohupで起動)。full_match.json の B/D(.lrdata・Lightroom除外)を、クラウド Photos/<NASの top 以降のパス> へ送る(フォルダ自動作成)。順序: 2026(2024-2026) → 2018 → 2019 → 残り。
- 再開は完了分 ~/.local/state/amazon_photos/backlog_done.json に記録、ログ backlog.log。完了[DONE]/停止[ERROR]はTeamsへ。
- cron(20分ごと自動再開)の追加は権限で拒否されたため未設定。cookie切れ等で止まったら手動で `python3 ~/bin/raspi_upload_backlog.py` を再実行(続きから再開)。
- 開始直後は2026年の新入社員写真(Output)が409(クラウドに同内容あり)=dup で高速に進む。

## 2026-12-08 22:00 — backlog送信のcron追加(本人許可)
Status: open
- 本人許可のうえ、ラズパイcronに `*/20 * * * * raspi_upload_backlog.py`(出力 backlog.out)を追加。flockで多重起動なし、cookie切れ後はログインすれば20分以内に続きから再開。完了後は対象0で何もしない。
- 完了したらこのcron行を外す(未アップ0件確認後)。
- 引き継ぎ: 新チャットでは「raspi_home_setup の 2026-12-08 22:00 を読んで、backlog送信の進捗を確認して」。

## 2026-12-10 00:50 — backlog送信(B+D 11,844件)の進捗確認と完了
Status: open(cron行の撤去待ち)
- 確認経過: 12-08 23:48 完了940/11,844(ok509・dup446)→ 12-09 04:34 完了3,380(ok2,942・dup448、失敗0、約12秒/件)→ 12-10 00:50 全件完了。
- 結果: 12-09 23:16:16 に完了。ok 10,774 / dup(409) 1,070 / fail 0 / skip 0。backlog_done.json=11,844件。以降の20分cron実行は対象0件で何もしていない。
- 残作業: ラズパイcron `*/20 * * * * raspi_upload_backlog.py` の撤去(本人許可のうえ。未アップ0は確認済み)。
- 補足: 2026年分のBは「別撮影の同番号」想定を抜き取りのみで確認。dup扱いの1,070件はクラウドに同内容あり。
## 2026-12-12 — NAS速度ボトルネック調査(計測のみ、設定変更なし)
Status: done
- 構成: Pi4(1.8GB, GbE eth0 1000M)、USB3ハブ経由でHDD6台(5Gbps共有)+USB2側にIO-Data 1TB(480M)。ntfs3マウント。Mac(en7 USB有線)→Pi。Macのマウント先は Tailscale IP 100.96.219.107(mount_nas.sh)。
- 計測: HDD単体(Pi内,direct) 156〜172MB/s、4台並列でも各130〜160MB/s=USB/HDDは律速でない。純ネット(nc) LAN直115MB/s、Tailscale経由77MB/s。実際のSMB(Tailscale経由、Mac→Pi) 約45MB/s。
- 転送中のPi: tailscaled 130〜140%CPU、smbd 30%、iowait 40%。SMB署名(AES-128-GMAC)有効。SoC温度81℃(throttled履歴0xe0000)。
- 結論: 主因=Tailscale(WireGuard暗号化)経由でマウントしていること+SMB署名+同期的HDD読み。対策案: LAN IP(192.168.0.16)でマウント、必要なら smb.conf で server signing=auto/ファン等の冷却。LAN SMBの実測は keychain の資格情報がIP別で未実施。
## 2026-12-12 — LAN IP直SMBの実測
Status: done
- Mac→ラズパイ SMB 読み(ARW 約130MB×4、同一フォルダ別ファイル交互): LAN IP 49/48/73MB/s、Tailscale IP 44/51MB/s。差は小さい=Tailscaleは主因でない。
- ラズパイ内ローカル読み(buffered)は160MB/s、nc(LAN)は115MB/s → HDDもNICも余裕。SMB層だけ約50MB/s。SMB中のPiはiowait 40〜70%、smbd 30%。
- smb.conf: use sendfile=No, aio read size=1, server signing=default。次の候補: use sendfile=yes / signing調整 / read raw 等(未実施、許可待ち)。
- LAN用の一時マウント(/Volumes/Photo_2022-2024-1)は解除済み。mount_nas.sh は未変更。
## 2026-12-12 — Samba設定チューニング試験(結果: 効果なし、元に戻した)
Status: done
- 試験(LAN IP, 約520MB/回, Piキャッシュ破棄): use sendfile=yes+aio read/write size=16384 → 49〜51MB/s(変化なし)。server signing=disabled → 46〜49MB/s(Macが署名をネゴシエートし続け、partial(AES-128-GMAC)のまま)。sdd read_ahead 512→8192KB → 48〜56MB/s(微増)。
- Mac側並列度: 1並列37 / 2並列45 / 4並列65MB/s(合計)。1ストリームの要求待ち(macOS smbfsのreadahead不足+Pi側iowait)が支配的。
- smb.conf は bak_perf_20261212_1112 から復元済み、read_aheadも512に戻した。恒久変更なし。
- 次の候補(未実施): Piのntfs3→ext4等への移行は大工事のため非推奨。Lightroom等で使う場合はプレビュー/スマートプレビューをSSDに持つ運用。macOSのnsmb.conf調整、Windows(個人)から同じ計測して比較。
