---
name: approval-runner-headless
description: 携帯承認の無人実行(approval_runner.py)の前提。PATH・実行場所・成否判定
metadata:
  type: project
---
2026-11-27、`.claude-sync/Scripts/relay_watch/approval_runner.py` を修正(appr-001が node を実行できず未実施なのに [DONE] になったため)。
- PATH末尾に /opt/homebrew/bin と /usr/local/bin を追加。
- 実行場所は Dropbox のワークスペース直下(以前はホーム)。ホーム配下の他のファイルを直接読み書きする作業は通らないことがある(例: `ls ~/.config/dify_llm/` は拒否)。
- 最終行が `RESULT: ok` でないと「未完了」扱い。

**How to apply:** 無人向けタスクの指示はワークスペース直下からの相対パスで書き、コマンドは1つずつ、`node` はフルパスにしない。[DONE]通知が来ても `approvals/done/appr-NNN.result.md` を確認する。関連: [[muse_ai_boss_channel]] [[dify_llm_backend]]
