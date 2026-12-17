---
name: feedback_video_qa_must_check_audio
description: 動画の点検は画面だけでなく音声も機械的に確認する(後半の読み上げ欠けを本人が発見した)
metadata:
  type: feedback
---

動画を作ったら、字幕の各行の時間帯に音が入っているかを全本数で確認してから「完成」と報告する。

**Why:** 2026-12-01、タイAI研修のCopilot版71本が後半無音のまま完成報告していた(ffmpegのamixで欠落)。
**How to apply:** narration.py の silent_cues() 相当で点検。入力の多いamixは使わず波形を直接並べる。
