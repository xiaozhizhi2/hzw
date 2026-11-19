import pymysql, requests
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
cur.execute("SHOW COLUMNS FROM cu_cpe_vpn"); print('cu_cpe_vpn cols:',[r[0] for r in cur.fetchall()])
cur.execute("SELECT * FROM cu_cpe_vpn")
cols=[d[0] for d in cur.description]
for r in cur.fetchall(): print(dict(zip(cols,r)))
c.close()
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for label,N in (('cpe01','01df4d8e-e4c7-4660-96c8-bd04c07ff963'),('cpegw','394cd95a-3ab3-46be-8e93-dd136915b53a')):
    r=requests.get(f'{MGR}/config/nodes/{N}/interfaces/ethernets',headers=H,timeout=20)
    print(label,[(e.get('name'),e.get('isConfigured'),[ip.get('ipv4') for ip in e.get('ipAddresses',[])]) for e in r.json()['rows']])
