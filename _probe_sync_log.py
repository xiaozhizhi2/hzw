import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SHOW COLUMNS FROM mgr_cm_cfg_sync_log"); cols=[r[0] for r in cur.fetchall()]
print(cols)
cur.execute("SELECT COUNT(*) FROM mgr_cm_cfg_sync_log"); print('rows',cur.fetchone()[0])
cur.execute("SELECT * FROM mgr_cm_cfg_sync_log ORDER BY created_time DESC LIMIT 5")
for r in cur.fetchall(): print({k:str(v)[:40] for k,v in zip(cols,r)})
c.close()
