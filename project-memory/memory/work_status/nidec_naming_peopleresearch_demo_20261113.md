---
name: nidec-naming-peopleresearch-demo-20261113
description: 2026-11-13 局員向けデモ: Agency OS戦略→ネーミング20案→People Research評価の進捗と再開点
metadata:
  type: project
---
Status: in-progress
- Agency OS: research/findings.md、strategy/planner-a.md・planner-b.md 作成済み(workspace、前案件は _archive/nidec-components-20261005)。synthesis.md は未作成。
- ネーミング20案(T1〜T4=Planner A定義): データ=Work/Client/Nidec/作業履歴フォルダ/names_data_T1-T4_20261113.py。PPTX(表紙/全体マップ/20案×1枚/評価一覧)は未作成。dentsuテンプレ→sectionLst・未使用レイアウト削除→open。
- People Research: 9222でなく 9226 で開いて確認済み(ログイン済み、新規調査ボタンあり)。設計=Work/Client/Nidec/PeopleResearch設計_ネーミング比較_20261113.md。調査開始は明示OK待ち。コパル系2案は調査対象外。
- ブラウザ操作はこのチャットだけ headed(9226、窓は画面表示中)。終了後は窓を画面外へ戻す。
- 中断: CCS(Audience Builder)分析は途中(Japan 2026 技術職×技術/AI設問の metrics は ab_client のエラー握りつぶしで未取得。再開時はデバッグ版を使う)。

## 追記(People Research実演、2026-11-13)
- 9226のPRタブで「新規ペルソナを作成」→性別 男女・年代25〜55ドット・地域モーダル「全国(47都道府県)」→保存・特性「会社員（技術系）」入力+Enterまで実行。**確認できていない**: 特性チップが付いたか、対象人数表示が「...ss」のまま(未確定)。再開時は先に画面で人数(期待値は約1,071ss)と性別・年代の選択状態を目で確認し、ずれていれば入れ直す。
- 未実施: 質問追加(9問)、調査開始。調査開始は明示OK(デモ依頼=実行依頼と受け取ったが、設問入力が済んでから最終確認する)。
- 操作のコツ(追加): 地域モーダルの「全国」は `button:visible` で hasText '47都道府県'。getByRoleの名前一致は改行入りで外れる。Playwrightスクリプトは終了時に process.exit(0) が必須(無いと接続が残って終わらない)。ab_client.jsは finally で exit(0) するためエラーが見えない。
- スクリプト: scratchpad(pr_lib.js, pr1〜pr6.js)=セッション終了で消える。
- 窓は画面表示中のまま。作業後は画面外(-2500,-2500)へ戻す。
