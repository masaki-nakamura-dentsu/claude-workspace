# 承認フロー(携帯からボタン1つで承認)  2026-11-17 制定(Claude Code×ペト合意)
1. Claude Code: `pending/appr-NNN.md` を作る(task番号・実行内容・影響・取り消し可否・期限24h)。museチャットでペトに「appr-NNNの承認依頼を中村さんに出して」と送る。
2. ペト: 選択肢ウィジェット(承認する/却下/保留)を中村さんの携帯に出す。取り消せない操作(削除・送信・購入)は承認後にもう一度「実行しますか」の確認を挟む。
3. 中村さんがタップ→ペトが `decided/appr-NNN.md` に書く(decision: approve/reject/hold、日時、承認された内容の要約をそのまま転記)。書いたら読み直して検証。押した直後にチャットで復唱し、数分は取り消し(cancelled上書き)できる。
4. Claude Code: 実行前に decided の要約が pending と一致、期限内、cancelledでないことを照合。承認なら実行→`done/` へ移動。却下・期限切れ・不一致は実行しない。
承認フローで実行できるのはペト発・Claude発を問わず、中村さんが事前に許可した範囲内の操作のみ。認証情報・機密の転記はしない。
## pending/decided の書式
```
id: appr-001
task: task-034
action: (何を実行するか1〜3行)
impact: (影響・取り消せるか)
expires: 2026-11-18T07:00
```
decided は上記+ `decision:` `decided_at:` `summary:`

## 無人実行(2026-11-17 ユーザー承認: 外出中でも承認直後に実行)
`Scripts/relay_watch/approval_runner.py` が decided の新着で自動起動。条件をすべて満たすときだけ `claude -p` で実行:
decision=approve / decided_byに「中村」/ 期限内 / pendingのaction=decidedのsummary / **pendingに `runner: headless`** / 削除・送信・投稿・購入・支払・解約・権限・共有・push等を含まない / 3分の取り消し猶予後もapprove。
満たさなければ実行せずTeamsに[WAIT]。開始[INFO]・完了[DONE]/失敗[WARN]をTeamsに送る。許可ツールは Read/Write/Edit/Glob/Grep と限定Bash(python3,ls,cat,open,mkdir,cp,node)。ログ=~/.claude-state/approval_runs/。
不可逆操作・無人に向かない作業は `runner: headless` を付けず、対話セッションで二段確認して実行する。
