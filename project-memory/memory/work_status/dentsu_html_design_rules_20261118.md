# 電通HTMLデザインルール(dentsu-html skill)作成 2026-11-18
Status: done（本人承認 2026-11-18「とても良い」。skills/はDropbox同期、git管理外）
- タグ社HTML(artifact 3A184ZCQLLzp86yVFNPiUq)の構造を抽出し、電通フォーマットのHTMLデザインルールをスキル化: `.claude-sync/skills/dentsu-html/`（SKILL.md / dentsu-html.css / specimen.html）。`~/.claude/skills/dentsu-html` にsymlink済み。
- 見本artifact(非公開): https://claude.ai/artifact/PsAw15gUrrj7DmdzDr9aDr（v2）。
- v1は参照元の黒＋赤をそのまま移植 → 「PPTの色と違う」と指摘。v2でPPTテンプレV1実物から実測（背景: grey縦グラデ#BEC4CE→#A9AFBB / off-white #E8E8E8 / off-black #303030、黒太字、細い色線＋円のネットワーク装飾、下端の細い黒線、書体Verdana）に置換。accent #FE5021は面で塗らず線・点・数字に限定。
- 教訓: 色・書体は参照元ではなく、ユーザーが基準とする元フォーマット(PPT実物)から実測して決める。レンダリングは qlmanage で1枚ずつ（soffice変換は通らなかった）。
- 未了(任意): スマホ幅390pxの確認、実案件での微調整。memory登録済み: f_dentsu_html_design_rules
## 追記 2026-11-18 他マシン展開
Status: in_progress（個人Mac・Windowsのrelay結果待ち）
- 会社Mac: ~/.claude/skills/dentsu-html は symlink済み(install_skills.sh対象)。
- relay依頼: personal_mac_inbox / windows_inbox の task-dentsu-html-skill (pending)。shared_skills_setup を15個に更新。
- このセッションで続けるHTMLページの内容は、本人から未指定（次に聞く）。

## 追記 2026-11-18 アニメーション追加
Status: done（スキル側）
- dentsu-html-motion.css/js を追加、specimen.htmlに「Motion」節＋埋め込み、SKILL.md §5.5・v3。Playwright(localhost)でカウントアップ/棒/線/リング/進捗線の動作確認済み。スマホ幅390pxは未確認。他マシンはsymlink/ジャンクションなので自動反映(Windowsがコピー運用なら再コピー)。
