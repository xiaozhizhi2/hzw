# -*- coding: utf-8
import sys, pymysql
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
import uuid
rd='AT'+uuid.uuid4().hex[:9]
cl.delete([{"RequestID":rd,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":"9777"}])
print('del9777',cl.wait_terminal(rd,timeout=180)['processID'])
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("""SELECT request_id,biz_code,description,status,created_time FROM cu_request_log
 WHERE created_time BETWEEN '2026-11-17 03:23:30' AND '2026-11-17 03:25:30' ORDER BY id""")
for x in cur.fetchall(): print(x)
c.close()
