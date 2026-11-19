import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SHOW COLUMNS FROM mgr_dm_device_controller_link"); cols=[r[0] for r in cur.fetchall()]
print(cols)
for nm,dev in [('ref','3d24fe04-4b83-4765-99b5-2332d24b4add'),('my','9dcd57c0-762f-4ad7-9675-4ea529cf8263')]:
    cur.execute("SELECT * FROM mgr_dm_device_controller_link WHERE device_id=%s",(dev,))
    print('===',nm)
    for r in cur.fetchall():
        for k,v in zip(cols,r): print(' ',k,'=',str(v)[:80])
c.close()
