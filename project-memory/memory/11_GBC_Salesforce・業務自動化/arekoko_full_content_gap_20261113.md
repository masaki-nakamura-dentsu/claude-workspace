---
name: arekoko_full_content_gap_20261113
description: ChatGBCがアレココのKnowledges/Tools添付(426件)しか見ていない。DocLib・Shared Documents・お知らせ・教えてGBC・動画(局会等)が未取込の実態調査(2026-11-13)
metadata:
  type: project
---
2026-11-13 中村さん依頼: ChatGBCがナレッジ以外のアレココ全コンテンツ(例: 過去の局会動画。意外とアクセスがある)も必要に応じて答えられるようにしたい。

調査結果(会社Mac 9226、SharePoint REST、読み取りのみ。GBCarekoko site):
- 現状の取込 = Knowledges(280)/Tools(27)リスト+DocApp添付のpdf/pptx/docx/xlsx 426件のみ([[arekoko_catalog_project]])。fetch_arekoko_meta.js は Knowledges/Tools の2リストだけ、download_arekoko_files.js の EXT は pdf/pptx/docx/xlsx のみ。
- 未取込:
  - サイトのドキュメント(DocLib)945件: ☆チームビルディング414 / ☆局員向け資料228 / ☆各部紹介130 / GBCアカデミー43(動画) / 局会アーカイブ5(Kyoku_Video: 2026年5・6・7・9・10月局会 mp4) / 事務局管理18 ほか。mp4 は59本。
  - ドキュメント(Shared Documents)1,228件: General444 / 業管・総務課からのお知らせ284 / クレデン共有チャネル113 / 教えてGBC添付102 / DEI・CSR41 ほか。pdf496 pptx280 xlsx109 docx71 msg40 mp4 6。
  - リスト: お知らせ・更新情報222件、教えてGBC(Q&A)63件、戦略企画部25、News4、Teams Wiki Data17。
  - 動画: DocLib59+Shared Documents6+DocApp8(うち既知6)+SiteAssets/Manual(サイト操作マニュアル動画)。局会動画は DocLib/局会アーカイブ/Kyoku_Video の5本(Teams会議の録音)。2026-08月度は無い。
- 検索API(_api/search/query)は「不明なエラー」で使えない。リスト・ライブラリは _api/web/lists/getbytitle(...)/items?$select=FileLeafRef,FileRef で列挙できる(File_x0020_Sizeは無い)。
- 動画の中身は文字起こしが要る。Teams録音mp4は SharePoint/Stream 側に自動文字起こし(トランスクリプト)がある可能性があり、あれば取得するのが最安。無ければ Whisper 等のローカル文字起こし。
Next(未実施・本人判断待ち): ①範囲(全部 / 局員向け・局会・アカデミー・お知らせ・教えてGBC優先)、②動画の扱い(文字起こし→要約+タイムスタンプ付き目録/動画リンクだけ案内)、③権限・機密(局員限定資料やmsgの扱い)。方針が決まれば、取得→目録化は arekoko_source の既存パイプラインを拡張する。

## 2026-11-13 決定(中村さん)
- 範囲: アレココの全コンテンツを取り込む。動画は文字起こし不要、リンクと概要のみ。
- .msg 42件: 大半は2020〜21年の外部ニュースレター・セミナー案内(PSI週次20、日中経協等約16、業界ニュース約5、社内2)。取込は本文のみ。
- 「Shared Documents/GBC局員.msg」は局員への一斉配信の宛先リスト(グループ11+個人13名+CC1、本文・添付なし)。個人名を含むため取込から除外。
- .msg は olefile/extract_msg が無く pip が会社Macで詰まるため、scratchpad に最小CFBパーサ(cfb.py)を自作して読んだ。取込時も同様の処理が要る。
