import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT device_sn,assign_to_org_id,owner_id FROM mgr_dm_device WHERE device_sn=%s",('0NW5QZWQK61BY',))
for r in cur.fetchall(): print('cbgw15',r)
cur.execute("SELECT device_sn,assign_to_org_id,owner_id FROM mgr_dm_device WHERE device_sn=%s",('0S5ZXRBMKTXJK',))
for r in cur.fetchall(): print('sharedCPE',r)
c.close()
