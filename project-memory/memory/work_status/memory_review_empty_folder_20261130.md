# 週次メモリレビューの空フォルダ通知 2026-11-30
Status: done
- 原因: cwd=/ の無人セッションでできる projects/-/memory もレビュー対象になっていた
- 対応: run_weekly_review.sh でメモリ本体のないフォルダを除外。bash -n と対象判定を確認(次回の実行は未確認)
