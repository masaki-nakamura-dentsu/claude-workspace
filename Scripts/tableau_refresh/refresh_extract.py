#!/usr/bin/env python3
"""Smart-KINMU Tableauワークブックの抽出(.hyper)を、GUIなし・トークンなしで更新する。

使い方:  .venv/bin/python refresh_extract.py 2611
  - Datasource(SK)/GBC_clensed_<YYMM>.csv を、twbx内の抽出に差し替え(同月の行は削除→追加)
  - 最新の Smart_KINMU(GBC)_vX.YY.twbx を元に、版を+0.01した新twbxを同フォルダへ保存(上書きしない)
  - 新twbxのパスを標準出力の最後の行に出す
"""
import csv, datetime as dt, glob, os, re, shutil, sys, tempfile, zipfile
from tableauhyperapi import (HyperProcess, Telemetry, Connection, TableName,
                             Inserter, SqlType, escape_string_literal)

ROOT = os.path.expanduser('~/Library/CloudStorage/OneDrive-電通/GBC戦略企画部_Smart-KINMU')
TBL = TableName('Extract', 'Extract')


def latest_twbx():
    best = None
    for p in glob.glob(os.path.join(ROOT, 'Smart_KINMU(GBC)_v*.twbx')):
        m = re.search(r'_v(\d+)\.(\d+)\.twbx$', p)
        if m:
            k = (int(m.group(1)), int(m.group(2)))
            if best is None or k > best[0]:
                best = (k, p)
    return best


def conv(v, t):
    if v is None or v == '':
        return None
    if t == SqlType.big_int():
        return int(float(v))
    if t == SqlType.double():
        return float(v)
    if t == SqlType.date():
        return dt.date.fromisoformat(v[:10])
    return v


def main(yymm):
    csv_path = os.path.join(ROOT, 'Datasource(SK)', f'GBC_clensed_{yymm}.csv')
    assert os.path.exists(csv_path), csv_path
    (maj, mnr), src = latest_twbx()
    dst = os.path.join(ROOT, f'Smart_KINMU(GBC)_v{maj}.{mnr + 1}.twbx')
    assert not os.path.exists(dst), f'既にあります: {dst}'
    work = tempfile.mkdtemp(prefix='twbx_')
    with zipfile.ZipFile(src) as z:
        z.extractall(work)
        names = z.namelist()
    hyper = glob.glob(os.path.join(work, 'Data', 'Extracts', '*.hyper'))[0]
    month = dt.date(2000 + int(yymm[:2]), int(yymm[2:]), 1)
    path_val = f'Datasource(SK)/GBC_clensed_{yymm}.csv'

    with open(csv_path, encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    with HyperProcess(Telemetry.DO_NOT_SEND_USAGE_DATA_TO_TABLEAU) as hp:
        with Connection(hp.endpoint, hyper) as c:
            cols = c.catalog.get_table_definition(TBL).columns
            names_h = [x.name.unescaped for x in cols]
            miss = [n for n in names_h if n not in rows[0] and n not in ('Path', 'F23', 'Combined')]
            assert not miss, f'CSVに無い列: {miss}'
            before = c.execute_scalar_query(f'select count(*) from {TBL}')
            null0 = c.execute_scalar_query(f'select count(*) from {TBL} where "年月" is null')
            c.execute_command(f'delete from {TBL} where "年月" = date {escape_string_literal(month.isoformat())}')
            after_del = c.execute_scalar_query(f'select count(*) from {TBL}')
            with Inserter(c, TBL) as ins:
                for r in rows:
                    r = dict(r, Path=path_val)
                    ins.add_row([conv(r.get(x.name.unescaped), x.type) for x in cols])
                ins.execute()
            total = c.execute_scalar_query(f'select count(*) from {TBL}')
            m_cnt = c.execute_scalar_query(
                f'select count(*) from {TBL} where "年月" = date {escape_string_literal(month.isoformat())}')
            bad = c.execute_scalar_query(f'select count(*) from {TBL} where "年月" is null')
    assert m_cnt == len(rows) and bad == null0, (m_cnt, len(rows), bad, null0)  # 年月nullは元から存在する行
    print(f'抽出: 前{before}行 → {month}分{before - after_del}行削除 → {len(rows)}行追加 → 計{total}行')

    # twb内の更新時刻だけ現在に(任意情報)
    twb = glob.glob(os.path.join(work, '*.twb'))[0]
    twb_new = os.path.join(work, f'Smart_KINMU(GBC)_v{maj}.{mnr + 1}.twb')
    os.rename(twb, twb_new)
    with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as z:
        for n in names:
            if n.endswith('.twb'):
                z.write(twb_new, os.path.basename(twb_new))
            else:
                z.write(os.path.join(work, n), n)
    shutil.rmtree(work, ignore_errors=True)
    print(dst)


if __name__ == '__main__':
    main(sys.argv[1])
