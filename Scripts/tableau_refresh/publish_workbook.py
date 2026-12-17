#!/usr/bin/env python3
"""Tableau Cloudへtwbxを公開(同名ワークブックを上書き)。個人用アクセストークン(PAT)で認証=MFA/パスワード不要。
設定: ~/.config/tableau_pat.json  {"server":"https://prod-apnortheast-a.online.tableau.com","site":"dentsugbc",
        "token_name":"...","token_value":"...","workbook_name":"(省略時は 'Smart' を含む名前を一覧表示して停止)"}
使い方: .venv/bin/python publish_workbook.py <twbx> --name Smart_KINMU(GBC)_FY202611   (一覧: --list)
"""
import json, os, sys
import truststore; truststore.inject_into_ssl()  # 会社MacのZscaler証明書(Keychain)を使う
import tableauserverclient as TSC
cfg = json.load(open(os.path.expanduser('~/.config/tableau_pat.json')))
auth = TSC.PersonalAccessTokenAuth(cfg['token_name'], cfg['token_value'], cfg['site'])
srv = TSC.Server(cfg['server'], use_server_version=True)
with srv.auth.sign_in(auth):
    wbs = list(TSC.Pager(srv.workbooks))
    if '--list' in sys.argv:
        for w in wbs: print(w.id, '|', w.name, '|', w.project_name, '|', w.updated_at)
        sys.exit(0)
    name = sys.argv[sys.argv.index('--name') + 1]
    prev = sorted([w for w in wbs if w.project_name == 'Smart-KINMU' and __import__('re').fullmatch(r'Smart_KINMU\(GBC\)_FY2026\d\d', w.name) and w.name != name],
                  key=lambda w: w.name)[-1]   # 直近の月次ワークブックと同じプロジェクト・同じ権限にする
    item = TSC.WorkbookItem(project_id=prev.project_id, name=name, show_tabs=True)
    new = srv.workbooks.publish(item, sys.argv[1], TSC.Server.PublishMode.CreateNew if not any(w.name == name for w in wbs) else TSC.Server.PublishMode.Overwrite)
    print('公開完了:', new.name, new.id, new.webpage_url, '(基準=', prev.name, ')')
    srv.workbooks.populate_permissions(prev)
    srv.workbooks.populate_permissions(new)
    print('権限(前月):', [(r.grantee.tag_name, r.grantee.id, dict(r.capabilities)) for r in prev.permissions])
    print('権限(新規):', [(r.grantee.tag_name, r.grantee.id, dict(r.capabilities)) for r in new.permissions])
