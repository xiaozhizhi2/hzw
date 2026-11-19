import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT id,device_sn,assign_to_org_id,owner_id FROM mgr_dm_device WHERE device_sn=%s",('0S6N8W23YXJ5N',))
for r in cur.fetchall(): print(r)
c.close()
