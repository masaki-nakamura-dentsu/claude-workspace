#!/bin/bash
# upload.py をNAS切断・異常終了時に再試行しながら実行する。引数なしなら既定のイベント順。
cd "$(dirname "$0")"
EVENTS=("$@"); [ ${#EVENTS[@]} -eq 0 ] && EVENTS=('#20261001' '#20261101')
for i in 1 2 3 4 5 6; do
  [ -d "/Volumes/Photo_2026-/Photos/2026" ] || [ -d "$HOME/nas_rw/Photos/2026" ] || osascript -e 'try
mount volume "smb://maxakisan@100.96.219.107/Photo_2026-"
end try' >/dev/null 2>&1
  /opt/homebrew/bin/python3 -I upload.py "${EVENTS[@]}" && break
  sleep 30
done
