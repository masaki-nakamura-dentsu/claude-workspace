## 2026-11-28
Status: done
What: 受賞者・プロの現像/レタッチ手法を調査しスキル photo-retouch-pro + retouch.py + LRプリセット9個を作成。複製DNGで動作検証(周波数分離/輝度マスク/スタック/レシピ/書き出し)。
Next: 本人が写真を指定したら実写で仕上げ。Lightroomでのプリセット表示確認は未実施。
## 2026-11-28 追加調査(海外の記事・論文・YouTube)
Status: in_progress
What: ユーザー依頼で海外の教え手の手法を追加調査。YouTube字幕(uvx yt-dlp)と記事本文をDifyで抽出し、skills/photo-retouch-pro/references に追記、retouch.pyに手法追加予定。作業物はscratchpad/yt。
Next: 抽出結果の統合→ツール追加→複製DNGで検証。
## 2026-11-28 追加調査 完了
Status: done
What: YouTube25本・記事・研究を反映。retouch.pyにlabBoost/localContrast/zoneCurve/tint/glow/median・mean合成、レシピ3追加(プリセット計12)。複製DNGと合成画像で検証。
Next: 本人が指定する写真で仕上げ。LRでのプリセット表示、lrb経由適用、PureRAWは未検証。
