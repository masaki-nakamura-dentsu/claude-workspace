---
name: excel-crash-20261104
description: Excelクラッシュ(EXC_BAD_ACCESS 0x10, v16.114)調査ログ
metadata:
  type: project
---
Status: in-progress
- 2026-11-04 クラッシュレポート解析: Excel本体nullポインタ、直前にMicrosoftCSI例外、VBA/アドインスレッド有
- 端末調査: Excel固有のクラッシュログはローカルに残っておらず突合不可。アドイン(xlam/xll/Startup)なし。Defender/Zscaler/Dropbox/OneDrive常駐。RAM16GB/swap使用14.5GB/15GB
