def clean(base):
    e=base
    for n in (1,2,3,4):
        e=f"replace(replace(replace({e},'</h{n}>','</p>'),'<h{n}>','<p>'),'<h{n} ','<p ')"
    return e
