import json,os,sys,glob,zipfile,tempfile
import truststore; truststore.inject_into_ssl()
import tableauserverclient as TSC
from tableauhyperapi import HyperProcess,Telemetry,Connection
cfg=json.load(open(os.path.expanduser('~/.config/tableau_pat.json')))
srv=TSC.Server(cfg['server'],use_server_version=True)
with srv.auth.sign_in(TSC.PersonalAccessTokenAuth(cfg['token_name'],cfg['token_value'],cfg['site'])):
    w=[x for x in TSC.Pager(srv.workbooks) if x.name==sys.argv[1]][0]
    d=tempfile.mkdtemp(); f=srv.workbooks.download(w.id,filepath=d)
zipfile.ZipFile(f).extractall(d)
h=glob.glob(d+'/Data/Extracts/*.hyper')[0]
with HyperProcess(Telemetry.DO_NOT_SEND_USAGE_DATA_TO_TABLEAU) as hp, Connection(hp.endpoint,h) as c:
    for r in c.execute_list_query('select "年月",count(*) from "Extract"."Extract" where "年月">=date \'2026-09-01\' group by 1 order by 1'): print(r)
