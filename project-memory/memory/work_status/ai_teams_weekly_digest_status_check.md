# 社内AI関連Teams週次ダイジェスト 稼働状況チェック

## 2026-08-31T09:35+09:00 (d14461)
Status: done
What: ユーザー依頼でweekly_ai_digest自動化の稼働状況を調査。launchd(月曜8:00)は正常発火・実行済(8/31 8:15)だが、前回本番実行(8/25 23:38 UTC、投稿対象なしでスキップ済)から6日未満のため今回もガードでskip——監視対象チャンネルへの新着メッセージが8/25以降実際に0件であることをteams_messages.jsonlで確認し、見逃しではなく正しい動作と判断。teams_daemon(常駐、直近更新確認済)・web_tips_collector(6時間おき、本日も新規収集あり)は共に正常稼働。weekly_ai_digest出力フォルダ(Dropbox)には本番ファイルはまだ0件(過去はテスト投稿のみ)。8/27発見の未修正バグ2件(重複トピック排除漏れ、出典名空欄)は[[ai_teams_weekly_digest]]に記録済み・ユーザーからの修正依頼はまだ無し。
Next: ユーザーに状況報告済み。次回本番実行は次週月曜(9/7)見込み。バグ修正の要否はユーザー判断待ち。

## 2026-08-31T10:20+09:00 (d14461)
Status: done
What: ユーザー指示により(1)6日ガードを暦週(JST月曜始まり)ベースの`same_jst_week()`に置換(RunAtLoad対策の日次重複防止は維持しつつ、月曜到来時は必ず実行されるよう修正)、(2)本日分を本番モードで実行、(3)重複トピック排除漏れバグを`dedupe_topics()`追加+プロンプト強化で修正、(4)出典名空欄バグを`resolve_missing_sources()`(source_mid/source_urlからの決定的逆引き)で修正。実行時に投稿検証ロジック自体のバグ(メッセージ件数比較のfalse negative)も発見し、内容ベース検証に修正。今回の投稿は実際には成功していたことをブラウザ実データで確認し、state fileとアーカイブMarkdownを手動で整合させた。詳細は[[ai_teams_weekly_digest]]。
Next: 来週月曜(9/7)の自然発火で新ガード・新検証ロジックが正しく動くか確認。

## 2026-11-02 週次ダイジェスト未着の調査・修正
Status: done
- 原因: TeamsのUIが英語化し、`weekly_ai_digest.py` の日本語依存3点が失敗(自分チャット「(あなた)」→「(You)」、入力欄placeholder「メッセージを入力」→「Type a message」、送信ボタンdata-tid `newMessageCommands-send`→`sendMessageCommands-send`)。
- 修正: `_is_self()`追加、入力欄は `[data-tid="ckeditor"]` で検索、送信ボタンは新旧両対応。手動実行で投稿成功(7トピック)、state更新済み。
- 教訓: Teams UI言語や内部IDが変わると壊れる。次回失敗時はまず文言/data-tidの変更を疑う。
