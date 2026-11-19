import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
d={}
for nm,node in [('ref','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    cur.execute("SELECT biz_cfg_json FROM mgr_cm_node WHERE id=%s",(node,))
    d[nm]=json.loads(cur.fetchone()[0])
def keys(o,p=''):
    out=set()
    if isinstance(o,dict):
        for k,v in o.items(): out|=keys(v,p+'.'+k)
    else: out.add(p)
    return out
kr,km=keys(d['ref']),keys(d['my'])
print('only in ref:',sorted(kr-km))
print('only in my :',sorted(km-kr))
c.close()
