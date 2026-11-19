import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
for tbl in ['mgr_dm_device_operation_log','mgr_sbim_operation_task']:
    cur.execute("SHOW COLUMNS FROM "+tbl); cols=[r[0] for r in cur.fetchall()]
    print('===',tbl,cols)
    cur.execute("SELECT * FROM "+tbl+" ORDER BY 1 DESC LIMIT 3")
    for r in cur.fetchall():
        print({k:str(v)[:80] for k,v in zip(cols,r)})
c.close()
