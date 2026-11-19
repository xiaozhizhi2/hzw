import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
for nm,dev in [('ref','3d24fe04-4b83-4765-99b5-2332d24b4add'),('my','9dcd57c0-762f-4ad7-9675-4ea529cf8263')]:
    cur.execute("SELECT task_state,device_type,os_type,os_version,release_version,is_deleted,mac0 FROM mgr_dm_device WHERE id=%s",(dev,))
    print(nm,cur.fetchone())
c.close()
