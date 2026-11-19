import requests, pymysql, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for name,nid in [('cpe01','3aecda28-5610-4aee-83cf-a0c31215e24d'),('cpegw','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    r=requests.get(f'{MGR}/config/nodes/{nid}/interfaces',headers=H,timeout=20)
    rows=r.json()['rows']
    print(name,'interfaces:',[(x.get('fullName'),x.get('ipv4')) for x in rows])
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT serial_num,cust_vpn_id,status,is_deleted,port_conf,vpn_conf FROM cu_cpe_vpn WHERE serial_num='0S6M1M1AEXJGA'")
for r in cur.fetchall():
    print('VPN row sn',r[0],'vpn',r[1],'status',r[2],'del',r[3])
    print('port_conf',r[4]); print('vpn_conf',r[5])
c.close()
