---
name: f_gem_manga_prompt_lessons_ep16
description: Gem 4コマ生成で効いた指示(第16話): title_area文字限定、人数固定、台詞1回描画、腹膨張progression。細部はPhotoshopへ切替OK
metadata:
  type: feedback
---
- title_areaは「この1行の文字のみ、ロゴ/他の文字なし」と文字列まで書くとシリーズロゴの混入が消える。
- 同じキャラが2人になる事故→`character_count_rule`(コマごとにちょうど何人、〇〇は1人のみ)。
- 台詞崩れ/重複→`text_rendering_rule`(各セリフを1度だけ字どおりに)。
- 体型変化(腹が膨らむ等)は「コマ別のprogression」を書くと2コマ目から反映される。
- ユーザー方針(2026-11-12): 1コマ目から完璧を求めず、細かい文字・小物の直しはPhotoshopで行う。ClaudeはGemでの再生成を重ねすぎない(v5で打ち止め)。
- 「翌日」等のキャプションボックスが勝手に入ることがある(no_caption_boxes指定でも)。
[[globalq_4koma_manga_project]] [[feedback_manga_natural_plot_logic]]
