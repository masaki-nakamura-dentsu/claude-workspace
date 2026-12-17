"""新規タブを既存ウィンドウ内に開く共通関数(context.new_page()は別ウィンドウを作るため)。
ルール: memory feedback_one_window_per_account。複数ウィンドウがあると最後にアクティブなウィンドウに入る。"""

def new_tab(ctx):
    br = ctx.browser
    if br is None or not ctx.pages:
        return ctx.new_page()
    bs = br.new_browser_cdp_session()
    try:
        with ctx.expect_page() as info:
            bs.send("Target.createTarget", {"url": "about:blank", "newWindow": False})
        return info.value
    finally:
        try: bs.detach()
        except Exception: pass

async def new_tab_async(ctx):
    br = ctx.browser
    if br is None or not ctx.pages:
        return await ctx.new_page()
    bs = await br.new_browser_cdp_session()
    try:
        async with ctx.expect_page() as info:
            await bs.send("Target.createTarget", {"url": "about:blank", "newWindow": False})
        return await info.value
    finally:
        try: await bs.detach()
        except Exception: pass
