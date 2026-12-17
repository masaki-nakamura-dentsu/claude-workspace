# post_prep.js — Global Q 告知投稿の下準備(スクショ不使用)
Teams(GBC一般)とViva Engage(Global Q名義)の投稿を、**投稿ボタンの直前まで**入力する。確認はDOMテキストのJSON出力(件名/本文先頭/@GBC/リンク/添付/名義)。ユーザーが画面で見て押す。
- 使い方: `node post_prep.js config.json [teams|viva|both]`。config例は `config_example_ep16.json`。
- Teams: 件名必須・@GBCメンション・URL末尾スペースでリンク化・画像添付(1枚)。チャネルは末尾一致のtree-item-valueで特定(部分一致は誤爆する。2026-11-20に別チャネルを開きかけた)。
- Viva: 9232(Global Qログイン)必須。ダイアログ内に「Global Q」が無ければ中止。画像アップロード完了=Postボタン有効化で判定。
- 注意: 2026-11-20作成。手作業で成功した手順をまとめたもの(通し実行は未検証)。初回は出力JSONと、必要なら最小限のclip画像1枚で確認。
- Playwrightタブ順は変わるので index 指定しない(タイトル/要素で特定)。使い終わった自分のタブは投稿後に page.close()。
