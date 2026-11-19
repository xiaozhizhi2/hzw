import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SHOW COLUMNS FROM mgr_cm_cfg_template"); cols=[r[0] for r in cur.fetchall()]
print(cols)
for tid in ['1a876665-ee1d-4156-8e30-d89ec22c82c4','c31db060-6482-466d-8ffe-b6f61c816225']:
    cur.execute("SELECT * FROM mgr_cm_cfg_template WHERE id=%s",(tid,))
    r=cur.fetchone()
    print('===',tid)
    if r:
        for k,v in zip(cols,r): print(' ',k,'=',str(v)[:150])
c.close()
