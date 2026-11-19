import pymysql, json, requests, datetime
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
GW='394cd95a-3ab3-46be-8e93-dd136915b53a'
cur.execute("SELECT id,cfg_json FROM mgr_cm_node_biz_object WHERE node_id=%s AND is_deleted=0 AND name='eth1' AND biz_type='InterfaceEthernet'",(GW,))
row=cur.fetchone()
print('backup:',row[1])
target={"mtu":None,"vrf":None,"name":"eth1","rate":None,"vlan":None,"tcpMss":None,"wlType":None,
        "disable":None,"network":None,"firewall":None,"ipFamily":None,"circuitId":None,
        "isConfiged":1,"description":None,"ipAddresses":[],"isConfigured":1,
        "redirectIntfName":None,"ipAddrNoDefLinkLocal":None}
cur.execute("UPDATE mgr_cm_node_biz_object SET cfg_json=%s WHERE id=%s",(json.dumps(target),row[0]))
c.commit(); c.close()
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
r=requests.get(f'{MGR}/config/nodes/{GW}/interfaces/ethernets',headers=H,timeout=20)
e=next(x for x in r.json()['rows'] if x['fullName']=='eth1')
print('eth1 via API now: isConfigured=',e['isConfigured'],'wlType=',e['wlType'])
