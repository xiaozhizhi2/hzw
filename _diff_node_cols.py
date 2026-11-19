import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SHOW COLUMNS FROM mgr_cm_node")
cols=[r[0] for r in cur.fetchall()]
data={}
for nm,node in [('ref','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    cur.execute("SELECT * FROM mgr_cm_node WHERE id=%s",(node,))
    data[nm]=dict(zip(cols,cur.fetchone()))
for k in cols:
    a,b=data['ref'][k],data['my'][k]
    if a!=b:
        print('###',k)
        print(' ref',str(a)[:200]); print(' my ',str(b)[:200])
c.close()
