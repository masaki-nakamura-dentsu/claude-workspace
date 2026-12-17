
# 自動修復 2026-11-30 週次AIダイジェスト 自分チャット未発見(N650893 会社Mac)
- Date: 2026-11-30 08:27-08:45 JST
- Status: done
- 原因: ログイン切れではなく、Teams左レールの「未読」フィルターがオンで既読の自分チャットが一覧に出なかった。
- 対応: weekly_ai_digest.py の post_html_to_self_chat() に投稿前のフィルター解除を追加(.bak_202611300834前後あり)。調査中に9226ブラウザが終了していた(原因不明)ため画面外・非フォーカスで再起動。launchctl kickstartで再実行1回→6トピック投稿・アーカイブ(_20261129.md)成功。
- 参考: teams_daemon.py も同じレールを読むため、フィルターがオンの間は巡回対象が減る(今朝は対象4件)。コードは未変更、今回の解除で画面状態は戻った。

# 自動修復 2026-11-30 ChatGBCクレデン 9226未起動(N650893 会社Mac)
- Date: 2026-11-30 08:53 JST
- Status: done
- 判定: 回復済み(別セッション対応、[[chatgbc-credential-9226-20261130]])。08:31の--force実行が===done、last_run.txt=2026-W49、9226は応答あり。
- 本修復での変更なし(bash -n OKのみ確認、再実行なし)。9226自動起動の追加分は実起動未テスト。

# 自動修復 2026-11-30 ChatGBC駐在員 Skillバックアップ失敗(N650893 会社Mac)
- Date: 2026-11-30 10:03-11:35 JST
- Status: done
- 原因: launchd(overseasstafflistsync→update_agency_os_pack.py)経由はPATHに /usr/local/bin が無く node: command not found。weekly_overseas_staff_deploy.sh に export PATH を追加。
- 2つ目のバグ: 末尾の通知行 `$o→${n}` が unbound variable で exit 1。`${o}→${n}` に修正(構文・展開テストのみ、全体の再実行はしていない)。バックアップ .bak_202611301004前後。
- 再実行2回: 1回目はスリープ前後の回線断で失敗、2回目(11:25)でSkill v287一致・Dify 2ナレッジ一致。DONE通知は上記バグで未送信。
- GBC2写しがchatgpt.comのタイムアウトで失敗→chatgbc_mirror_gbc2.js を単体で1回再実行し v12 反映・照合OK、wsは電通に戻した。
- 呼び出し元のハッシュは旧値のまま(翌週deployが呼ばれても「Skillは最新」になるだけ)。
- 参考(未対応): 同日の駐在員リストsyncで過去月xlsxが「Resource deadlock avoided」で読めずスキップ(OneDriveオンライン専用と推定)。新規コピー0件、履歴再生成は完了。
