# ZUNO ナレッジ提供フォーム 月次提出（GLOBAL ICE-BREAKING NEWS）
Status: done (2026-11-06 11月号提出済、事務局の完了連絡待ち)
- 毎月、杉山さん作成のICE-BREAKING NEWS(pptx/pdf)を社内ZUNOへ提出する。ID7987の「掲載済案件の資料更新/追加」。
- 手順: 会社Mac共有ブラウザ9226でフォームを開く(forms.cloud.microsoft)→Q1ファイル2点アップロード→Q2=①dJ開示対象→Q3=確認しました(社外秘・持出厳禁)→Q4=都度用途の承認が必要→Q5=②更新→Q6=追加(先頭)※推測→Q7タイトル/Q8 URL=https://esq365.sharepoint.com/sites/dentsuZUNO#/knowledge/id=7987→Q9に代表者杉山・メンバー佐藤文・公開範囲→Q10=いいえ→Q11=該当するものはない→Q12=利活用なし→Q14/Q15確認→送信。
- 整理先: ZUNOフォルダ配下に「YYYYMMDD提出_GLOBAL-ICE-BREAKING-NEWS_YYYYMM」を作りファイルと提出記録を保存。
- 注意: 送信前にフォームのタブを閉じると入力が消える(1度やった)。条件分岐でQ11〜が出る。Q6の先頭/末尾はユーザー未確認。

## 2026-12-02 12月号（途中・翌日続き）
Status: in_progress（2026-12-03に再開）
- 依頼: 佐藤文さんから「今月もZUNOチーム共有を」(Dropbox共有リンクのZUNO用pptx)。
- 済: 提出フォルダ `全社ナレッジシェア推進(ZUNO)/20261202提出_GLOBAL-ICE-BREAKING-NEWS_202612/` に pptx(92MB)と、soffice変換のPDF(11MB)を保存。
- 注意: Dropbox上のZUNO用pptxは当初0バイト(オンライン専用)。`open -g`でDLした結果PowerPointで開いたまま(未保存で閉じてよい)。
- フォームURL: https://forms.cloud.microsoft/Pages/ResponsePage.aspx?id=v-LL_N6IxEmvkh6VAMsppO5esHls1KhDsvlsBnTQjnZUM0hERlVRV0s1VTlGT0RESVhVWjBVNlZIUSQlQCN0PWcu
- 未: フォーム入力・送信(会社Mac共有ブラウザ9226)。playwrightは /usr/local/lib/node_modules(outlook_cli配下にnode_modulesなし)。PDFはLibreOffice変換なのでレイアウト崩れを送信前に確認。
- 手順は上の11月号の記載と 20261106提出フォルダの提出記録に従う。

## 2026-12-03 12月号 送信完了
Status: done（事務局の完了連絡待ち）。提出記録は20261202提出フォルダ内。50MB超の添付はCDP DOM.setFileInputFilesで解決。Q15は radio、Q14は checkbox。playwrightは ~/sharepoint-capture/node_modules/playwright。
