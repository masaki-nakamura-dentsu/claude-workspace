# Homebrew Python 3.15 更新の影響調査(個人Mac)
Status: done

## 2026-11-28
- 11/15頃 python3 が 3.15.2 に。3.14のライブラリは引き継がれていない。
- 停止中: com.nakamura.webtipscollector.backup (truststoreなし、11/15以降)
- 復旧済: com.nakamura.aiteamsdigest.backup (11/24にplaywright導入後に投稿成功)
- 手動利用: dify_ask.py のPDF/pptx抽出が3.15で不可の見込み。fitz/pptx/lxml等なし
- 修正は本人の了承待ち(調査のみ実施)
- 修復実施: ~/.venvs/automation を作成し2件を切替、両方 exit 0。3.15に手動用ライブラリを再導入、dify_ask のPDF/pptx抽出を確認。詳細 [[homebrew-python-upgrade-breaks-jobs]]
Status: done
