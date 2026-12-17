# 個人Macの停止原因調査(2026-12-16)
Status: done
- 12/16 11:00:25 カーネルパニック(watchdogdが91秒応答なし)→11:00:52再起動。原因は Claude が並列実行した動画合成 render.py 8本のメモリ肥大(各16〜17GB、計約152GB / 実メモリ24GB)。
- 根因: segtest.seg(Apple Vision人物切り抜き)をフレームごとに呼ぶループで objc.autorelease_pool が無く、1フレーム約5.5MB残る。
- 作業は会社Macに引き継ぎ済み。個人Macでは続けない。
