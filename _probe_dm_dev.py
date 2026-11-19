import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SHOW COLUMNS FROM mgr_dm_device")
cols=[r[0] for r in cur.fetchall()]
data={}
for nm,dev in [('ref','3d24fe04-4b83-4765-99b5-2332d24b4add'),('my','9dcd57c0-762f-4ad7-9675-4ea529cf8263')]:
    cur.execute("SELECT * FROM mgr_dm_device WHERE id=%s",(dev,))
    data[nm]=dict(zip(cols,cur.fetchone()))
for k in cols:
    a,b=data['ref'][k],data['my'][k]
    if a!=b:
        print('###',k); print(' ref',str(a)[:120]); print(' my ',str(b)[:120])
c.close()
