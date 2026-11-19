import pymysql
FAB='a7666b85-6622-4635-a228-ac3a227c6b61'
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
for sn in ('0S6N8W23YXJ5N','0S6M1M1AEXJGA'):
    cur.execute("UPDATE mgr_dm_device SET owner_id=%s WHERE device_sn=%s",(FAB,sn))
    print(sn,cur.rowcount)
c.commit()
cur.execute("SELECT device_sn,assign_to_org_id,owner_id FROM mgr_dm_device WHERE device_sn IN ('0S6N8W23YXJ5N','0S6M1M1AEXJGA')")
for r in cur.fetchall(): print(r)
c.close()
