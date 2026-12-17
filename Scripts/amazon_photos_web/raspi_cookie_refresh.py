#!/usr/bin/env python3
"""個人Mac用: gmailブラウザ(CDP 9227)のAmazon cookieをラズパイ ~/.config/amazon_photos/ に更新する(値は出力しない)。
ラズパイの raspi_upload.py が cookie切れ(status.json=auth_error)になったときに実行。使い方: python3 -I raspi_cookie_refresh.py
"""
import os, subprocess, tempfile
from playwright.sync_api import sync_playwright
T = {'cookie.txt': 'https://upload-photos.amazon.co.jp/v2/upload', 'cookie_drive.txt': 'https://www.amazon.co.jp/drive/v1/nodes'}
with sync_playwright() as pw, tempfile.TemporaryDirectory() as td:
    b = pw.chromium.connect_over_cdp('http://localhost:9227')
    for n, u in T.items():
        s = '; '.join(f"{c['name']}={c['value']}" for c in b.contexts[0].cookies([u]))
        p = os.path.join(td, n); open(p, 'w').write(s); os.chmod(p, 0o600)
        subprocess.run(['scp', '-q', p, f'raspi:.config/amazon_photos/{n}'], check=True)
        print(n, len(s))
subprocess.run(['ssh', 'raspi', 'chmod 600 ~/.config/amazon_photos/*.txt; python3 - <<E\nimport json,os;p=os.path.expanduser("~/.local/state/amazon_photos/status.json");d=json.load(open(p));d["state"]="idle" if d.get("state")=="auth_error" else d.get("state");json.dump(d,open(p,"w"))\nE'])
