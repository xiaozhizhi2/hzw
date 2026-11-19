import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT name,cfg_json,is_deleted FROM mgr_cm_node_biz_object WHERE node_id='394cd95a-3ab3-46be-8e93-dd136915b53a' AND biz_type='InterfaceEthernet'")
import json
for nm,cfg,dl in cur.fetchall():
    j=json.loads(cfg); print('deleted' if dl else 'active', j.get('name'), j.get('vlan'), j.get('fullName'))
c.close()
