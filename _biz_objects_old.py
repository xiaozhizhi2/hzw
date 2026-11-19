import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT id,name,biz_type,cfg_json FROM mgr_cm_node_biz_object WHERE node_id=%s AND is_deleted=0 ORDER BY biz_type",('394cd95a-3ab3-46be-8e93-dd136915b53a',))
rows=cur.fetchall()
from collections import Counter
print(Counter(r[2] for r in rows))
for i,(id,name,biz,cfg) in enumerate(rows):
    print(i,biz,name,len(cfg or ''))
c.close()
