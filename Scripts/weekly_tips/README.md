# 週次AI Tips(アンバサダー向け)自動下書き
- 月曜(Mon-Fri未投稿なら毎回)のセッション開始時、SessionStartフック `session_hook.py` がClaudeに `prep.py` 実行を指示する。
- `prep.py`: その週のスライドだけのpptx+デモ素材zip+文面を `週次配信/週次配信_YYYYMMDD/` に作り、`teams_draft.js` で会社Mac(d.co.jp共有ブラウザ)のTeams「GBC AI業務活用PJ 共有会」入力欄に添付+本文を入れる(送信しない)。
- 本人が送信 or 「送って」→ `node send.js`。送信済みは `state.json` の posted に月曜日付を追加(Teams exportで自動判定もする)。
- 予定は `schedule.json`(新しい月分の資料ができたら週を追加)。
- 落とし穴: ファイル添付は合成クリックでなく Input.dispatchMouseEvent の実クリック+Page.setInterceptFileChooserDialog。宛先チャット名の確認を必ず通す(誤チャットに入れた事故あり)。
