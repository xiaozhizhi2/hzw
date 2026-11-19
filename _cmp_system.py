import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
def sysobjs(node):
    cur.execute("SELECT name,cfg_json FROM mgr_cm_node_biz_object WHERE node_id=%s AND biz_type LIKE 'System%%' AND is_deleted=0",(node,))
    return {nm:json.loads(cfg) for nm,cfg in cur.fetchall()}
a=sysobjs('e72a7a24-9a91-426d-a9fa-c31fb332fa6d'); b=sysobjs('394cd95a-3ab3-46be-8e93-dd136915b53a')
print('ref names',sorted(a)); print('my names',sorted(b))
for k in sorted(set(a)&set(b)):
    if a[k]!=b[k]:
        print('###',k); print(' ref',json.dumps(a[k],ensure_ascii=False)[:200]); print(' my ',json.dumps(b[k],ensure_ascii=False)[:200])
c.close()
