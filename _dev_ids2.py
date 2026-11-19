# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_mgr",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT id,device_sn FROM mgr_dm_device WHERE device_sn IN ('0S89BZCJ3BYP0','0S6N8W23YXJ5N')")
for r in cur.fetchall(): print(r)
c.close()
