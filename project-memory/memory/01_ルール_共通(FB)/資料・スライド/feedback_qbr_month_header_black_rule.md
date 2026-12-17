---
name: feedback_qbr_month_header_black_rule
description: QBR局管理数字Excel(進捗対示達/対前年/営業費/MSF/人件費/サマリー)の月ヘッダ黒塗り=確定月の線引きルールと更新手順(次回QBRでも適用)
metadata:
  type: feedback
---

月ヘッダ(1月〜12月)の黒塗り(黒地・白文字)=「データ確定(実績)月」。確定月まで黒、以降は白。次回以降のQBRでも毎回更新する(2026-11-09ユーザー指示)。

**線引き(11/9時点の運用)**
- 売上総利益(進捗 対示達/対前年 rows7,12)・サマリー(rows6,12)=CAS確定月まで(11月QBRは1-10月)。
- 貢献利益(rows38,43)・営業費・人件費・MSF=人件費・営業費の実績が確定した月まで(11月QBRは1-9月。10月は示達予算の仮置き)。MSFは実績が分からず貢献利益に合わせた(要確認)。
- 減価償却=全月黒のまま。サマリーのFY25 Actual(row50)は全月黒で触らない。
- 対象Excel: GBC実績・見込数字（2026年度）_update*.xlsx(SPO FY26 Q3に2本: …_update20261105 と …_01（B案件50%計上）)。両方更新する。

**Why:** 確定と見込の区別を表の見た目で示すため。6月までしか黒くなっておらず指摘された。
**How to apply:** グラフを保持するためopenpyxlで保存せず、sheet XMLの月ヘッダセルのs属性を黒xf(fillId=2,fontId=12)に差し替える(borderは各セルのxfを複製)。スライド(局管理数字 p111-117相当)の画像は該当セルをPILで反転(黒背景・白文字)して差替用pptx化。SPO上書きは編集ロック(LockedByUser)確認後、SP REST PUT(%を含む名前は GetFileByServerRelativePath(decodedurl=encodeURIComponent))。[[qbr_2026q3_draft]]
