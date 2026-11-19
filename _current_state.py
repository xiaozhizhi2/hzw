# -*- coding: utf-8
import pymysql, json
# cu-sdwan VPN records
db=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=db.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT id,serial_num,cust_vpn_id,status,is_deleted FROM cu_cpe_vpn WHERE serial_num='0S89BZCJ3BYP0'")
print('=== cu_cpe_vpn for cpe01 ===')
for r in cur.fetchall():
    print(r)
db.close()
# mgr active customer objects
db=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=db.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT name,biz_type,is_deleted FROM mgr_cm_node_biz_object WHERE node_id=%s AND (biz_type IN ('eNetSmartpathPath','eNetSmartpathPolicy','InterfaceEthernet','QOSShaper','QOSShaperBinding','Route')) ORDER BY biz_type,created_time",('eccb19cd-9fba-4b2d-a98d-6905ee375a11',))
print('=== mgr objects ===')
for r in cur.fetchall():
    print(r['biz_type'],'|',r['name'],'| del',r['is_deleted'])
