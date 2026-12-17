---
name: homebrew-python-upgrade-breaks-jobs
description: 個人MacのHomebrew python3更新でライブラリが消え自動実行が止まる。定期実行のPythonの置き場所
metadata:
  type: project
---
2026-11-15頃に個人Macの python3 が3.15.2になり、3.14のライブラリが引き継がれず、写真部PDFとweb tips収集が停止した(11-28修復)。

**Why:** Homebrewの版が上がると site-packages が別になる。失敗はログに残るだけだった。

**How to apply:**
- 定期実行は /opt/homebrew/bin/python3 を直接使わない。`~/.venvs/automation`(truststore/certifi/playwright)を使う: com.nakamura.webtipscollector.backup と aiteamsdigest.backup。
- 写真部PDF(com.nakamura.photoclubpdf)は /usr/bin/python3。失敗時はTeams通知。
- 手動用のライブラリは3.15に `pip install --user --break-system-packages` で導入済み。次の版上げでは再導入が必要。
- ライブラリ不足が出たら、まずPythonの版が上がっていないか見る。
