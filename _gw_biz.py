# -*- coding: utf-8
import pymysql, json
db=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=db.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT name,biz_type,cfg_json FROM mgr_cm_node_biz_object WHERE node_id='394cd95a-3ab3-46be-8e93-dd136915b53a' AND is_deleted=0 ORDER BY biz_type,name")
rows=cur.fetchall()
print('active objects:',len(rows))
for r in rows:
    extra=''
    if r['biz_type']=='InterfaceEthernet':
        j=json.loads(r['cfg_json']); extra='vlan='+str(j.get('vlan'))+' ips='+str([x['ipv4'] for x in j.get('ipAddresses',[])])
    print(r['biz_type'],'|',r['name'],extra)
