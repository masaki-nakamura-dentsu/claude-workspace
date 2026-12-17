---
name: feedback_video_tips_only_essential
description: 研修動画の末尾の確認ポイント(Tips)は必ず3つにしない。必ず押さえるものだけ1〜3個。毎回3つだと重要度が下がる
metadata:
  type: feedback
---

動画・資料の末尾の「確認3点」「3つのTips」は数合わせをしない。そのタスクで必ず押さえるものだけを重要度順に1〜3個。一般論(「よく読む」等)や動画内で既に分かることは入れない。

**Why:** 2026-12-13、毎回3つ入ると飽きられ、重要度が下がるため(本人指摘)。

**How to apply:** 生成は量産/spec.py のCHECK RULE、既存の絞り込みは trim_check.py、図解は viz.py/build.py(1〜3個可変)。会社Mac録画分の既存動画は未再生成。また「5営業日は最速」のような前提・注意書きはキャラのセリフにせず画面の字幕(note)にする。関連 [[feedback_character_video_continuity]]。
