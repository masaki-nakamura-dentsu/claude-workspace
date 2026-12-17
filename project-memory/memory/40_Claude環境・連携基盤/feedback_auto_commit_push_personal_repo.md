---
name: feedback_auto_commit_push_personal_repo
description: "個人リポジトリ(Dropboxワークスペース直下, maxakisan/personal-workspace)は、やり取りの区切りごとに自動コミットし、時々pushする(2026-12-16 本人指示)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 273c9bfa-098b-44c2-b8c3-69a02fe96f59
  modified: 2026-12-15T21:30:57.330Z
---

Dropboxワークスペース(`~/ICPTokyo2022 Dropbox/中村正樹`、origin=maxakisan/personal-workspace、PRIVATE)では、チャットのやり取りの区切りごとに自動でコミットする。pushは「時々」。

**Why:** 本人が2026-12-16に恒常指示。コミット/pushは通常は依頼があるときだけだが、このリポジトリについては持続的に許可済み。

**How to apply:**
- 区切り(返答の最後、work_status追記後)に、このセッションで触った変更をコミット。無関係な未コミット変更(他の作業中スクリプト等)は巻き込まず、触ったファイルだけ `git add`。
- コミット前に `.githooks/pre-commit`(直下。`.claude-sync/.githooks` は別物)を実行。ヒットしたら `--no-verify` で回避せず、ヒットファイルをステージから外し、内容を本人に一言伝える。
- コミットメッセージは日本語で要点を短く、末尾に Co-Authored-By を付ける。
- push の目安(私の運用ルール): ローカルが origin より5コミット以上進んだとき、または当日最初のコミット後。force push・履歴書き換えは必ず事前確認。
- push済みの内容は会社業務系memoryを含む(本人了承済み)。新たに社外情報が増える変更は従来どおり注意して一言添える。
- 関連: [[work_status_protocol]]
