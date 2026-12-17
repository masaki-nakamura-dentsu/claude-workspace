---
name: f_parallel_jobs_memory_check
description: 重い処理を並列実行する前にメモリ実測必須。PyObjC(Vision等)のループはautorelease_pool。2026-12-16に個人Macがパニック再起動
metadata:
  type: feedback
---

重い処理(動画合成など)を並列で流す前に、1本を長め(数千フレーム)に走らせてピークメモリを測り、並列数は「実メモリの半分 ÷ 1本のピーク」以下にする。実行中もメモリを監視し、超えたら止める。
PyObjCで Vision 等をループ呼び出しするときは、1回ごとに `with objc.autorelease_pool():` で囲み、さらに区切りごとに別プロセスにする。

**Why:** 2026-12-16、英語化動画の合成で render.py を8本並列にし、各16〜17GBまで肥大して個人Mac(24GB)が11:00にパニック再起動。作業が半日止まった。短い12秒テストだけで並列数を決め、メモリを見ていなかった。

**How to apply:** 長時間ジョブの開始時に、速度と一緒にメモリを測って報告する。
