---
name: teams-daemon-hang-20261104
description: 2026-11-04 Teams取込デーモンがdriver切断で固まり約5時間停止→復旧・再発防止
metadata:
  type: project
---
Status: done

- 11/4 09:26 に Playwright driver 切断(`Connection closed while reading from the driver`)後、teams_daemon.py が CPU 99.9% で固まり取り込み停止(最終取込 11/2 19:26)。ペト(muse.ai)が警告。
- 対応: `launchctl kickstart -k` で再起動 → 14:23 に新規135件取込。
- 再発防止: teams_daemon.py で driver切断検知時に `os._exit(1)`、plist を `KeepAlive={SuccessfulExit:false}` + `ThrottleInterval=60` に変更(旧版 `teams_daemon.py.bak_20261104`)。
- ペトへ muse_send.js(MUSE_PORT=9230)で経緯を共有済み。JCCH(返信済み)・テレビドアホン(受領済み)は対応不要と伝達。
- 関連: [[muse_ai_boss_channel]] [[local_work_data_export]]
