---
name: ai-consulting-vision-mg2027
description: 来年度(2027)のMGに入れる視座。現場のAI効率化から、電通の働き方・サービス提供方法をAI観点でコンサルする立場へ。参考本・Stanford HAI・Future of Work調査
metadata:
  type: project
---

(2026-11-27 本人インプット) 今は現場のAI活用・効率化が中心。今後は知識を得て、**電通の働き方やサービス提供の方法をコンサルする立場へ視座を上げる**という話があった。2027年度のMGに織り込みたい。
**How to apply:** 来年のMG・AI活用PJの企画を作るときに、この視座(効率化の実行者→働き方/サービス変革の助言者)を入れる。今年度MG([[mg-2026-rewrite]]は work_status)とは別。

## インプット
1. 本(今城氏の推薦): *The AI Marketing Canvas, 2nd ed.* — Venkatesan(UVA Darden)/Lecinski(Kellogg)、Stanford University Press、2026年。ISBN 9781503644335。https://www.sup.org/books/business/ai-marketing-canvas-second-edition
   - 本人の理解:「人間とAIの関係の現状と将来をまとめた本らしい」。Web検索で分かる範囲では**マーケター向けの5段階AI導入プラン**で、生成AI・エージェント型AI・GEOも扱う。5段階の名称と人間とAIの関係の扱いは未確認(出版社ページは取得失敗)。
2. Stanford HAI(人間中心AI研究所) https://hai.stanford.edu/ — 本人情報:電通が5,000万円を出して会員になったらしい(公開情報では未確認)。Corporate Affiliate Program あり。
3. 調査票 `~/Downloads/Future of Work Q4'26 Questionnaire V3 - FINAL PROGRAMMED.docx` — 調査中、データ未着(2026-11-27)。
   - N=1,000(従業員1,000人超企業。リーダー600/一般400、米加欧。**日本はスクリーンアウト**)。6層:構造/業務/意思決定権限/インセンティブ/基準/変化対応力+Flow at Work。冒頭表記は「Q1 Questionnaire / Version 2 (2026-11-16)」でファイル名(Q4'26 V3)と不一致。
   - 社内AI活用調査([[ai-survey-round2-plan-20261111]])と接続できる設問: Q21(成果物のAI依存度・4段階)、Q22(会社提供ツールの充足/シャドーAI)、Q15・Q27(障壁)、Q42(AIが生産性・集中に与えた影響)、Q32・Q35(事業価値・成功指標)。週あたり削減時間の設問はない。
   - データが届いたら、第2回調査の結果と並べて比較する(対象国・企業規模が違う点は明記)。

## 本の中身(2026-11-27 Web検索。本文は未読・二次要約ベース)
- 5段階: Foundation(データと基礎整備)→Experimentation(小さく試す)→Expansion(成功例を広げる)→Transformation(詳細未確認。一般には自動化・内製化で業務を作り替える段階)→Monetization(AI能力自体を収益化)。
- 2版(2026-01、282p): 5段階の枠組みは維持。予測AIと生成AIの2機能、価値の高いユースケースを選ぶ2x2。目次・agentic AIの章内容・人とAIの関係の扱いは未確認。
- ページ直接取得(WebFetch)は全URL失敗した。

## 2026-11-27 追記
- (本人指示) この本の内容は**2027年度MGの話**。2026年度MGの改訂には入れない。
- 購入形式: EPUB推奨と回答。sup.orgは会社Macから接続不可。eBook ISBN 9781503645851。2版のDRM有無は検索では未確認(Amazonは Kindle版で読めない形式、Perlegoは閲覧サービス)。

### 目次・序文(2026-11-27 本人貼付、2版)
- P1 課題と解: 1 Introduction / 2 Navigating / 3 Canvas。P2 基礎: 4 AI・ML / 5 生成AI・エージェント型AI / 6 マーケでの4ユースケース。
- P3 5段階: 7 要素 / 8 Foundation / 9 Experimentation / 10 Expansion / 11 Transformation / 12 Monetization / 13 3ブランドの事例。P4 変革を率いる: 14 Change Management / 15 Self-Assessment / 16 Call to Action。
- 序文: 5段階は初版から不変。生成AI・エージェント型AI・リスク・効果の節と事例を追加。
- 2027MGに直結しそうな章: 14・15(コンサル側の視座)、10・11、5。
- sup.orgの注文画面は「Academic Reader app必須」=Claudeはファイルとして読めない見込み。

### 購入先調査(2026-11-27)
- sup.org直販: Academic Readerのみ(コピー・印刷不可)=不可。Kobo=Adobe DRM、VitalSource=アプリ型(Dify Web検索)。
- 候補: De Gruyter Brill 個人向けeBook 30,95€、コードDGBHOLIDAY26で40%引き(12/15まで)。公式FAQ「eBookは全てDRM free、パートナー出版社の多くは全体PDFを外し章ごとDL」。本書の個人購入に当てはまるかは未確認→購入前に問い合わせ推奨。
- Web検索は会社Difyの `dify_web.py` が使える(調べ物はまずこれ。閲覧=特定ページを開く操作はできないのでheadlessで開く)。
- 規約(GTC)確認(2026-11-27): 7.6.9 第三者提供禁止／7.6.10 他形式への変換・ローカル検索システム利用・恒久保存の制限／7.6.12 テキスト・データマイニングは非営利のみ。AIの明記は無いが、本全体をClaude/Difyに読ませるのは抵触のおそれ→De Gruyterの許可が無い限り丸ごと読み込まない。本人が読んでメモ+短い引用を渡す形にする。
- 教訓: 電子書籍の購入先を勧めるときは、DRMだけでなく利用規約(AIに読ませられるか)も先に確認する。

## 読書サポート(2026-11-27開始)
- 本人が自費で自分の学びのために購入。Claudeは勉強の手伝い役(本全体は読み込まず、本人のメモ+短い引用で対話)。
- 提案した読む順: 1〜3章→5章→7章・15章(自己診断)→8〜12章→14章→残り。章ごとに「要点/自分の現場だと/分からない点」の3行メモ。
- (更新) 本人はメモでなくPDFを渡す方針。規約上の懸念(7.6.9〜7.6.12)は説明済み。扱い: 本人の学習目的のみ・章ごとに必要分を読む・会社Dify/ChatGBC/アレココ/共有フォルダに入れない・メモリには自分の言葉の要点だけ(本文を保存しない)・DRMは解除しない。この本は「Difyに回す」ルールの例外。
- 2026-11-27 本人がDe Gruyter Brillの章別PDFを購入し「Difyを使ってよい」と指示。場所: Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/01_AI活用/Project_AI業務活用PJ/20261127The_AI_Marketing_Canvas/ (ファイル-004〜-019=第1〜16章)。同フォルダに 学習ノート_章ごとの要点_20261127.md を作成。
