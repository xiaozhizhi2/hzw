import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
for dev in ['9dcd57c0-762f-4ad7-9675-4ea529cf8263','3d24fe04-4b83-4765-99b5-2332d24b4add']:
    cur.execute("SELECT name,config FROM mgr_dm_device_interface WHERE device_id=%s ORDER BY name",(dev,))
    print('===',dev)
    for nm,cfg in cur.fetchall():
        print(nm,json.dumps(json.loads(cfg),ensure_ascii=False))
c.close()
