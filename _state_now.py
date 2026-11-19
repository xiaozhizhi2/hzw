import pymysql, requests, time
# request status
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT request_id,status,description FROM cu_request_log WHERE request_id IN ('ATe3c9941a5','ATc6b6f7469')")
print('reqs:',cur.fetchall())
cur.execute("SELECT id,status,is_deleted FROM cu_cpe_vpn WHERE serial_num='0S6M1M1AEXJGA'")
print('vpn rows:',cur.fetchall())
c.close()
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for label,N in (('cpe01','01df4d8e-e4c7-4660-96c8-bd04c07ff963'),('cpegw','394cd95a-3ab3-46be-8e93-dd136915b53a')):
    t=time.time(); r=requests.get(f'{MGR}/config/nodes/{N}/interfaces/ethernets',headers=H,timeout=30)
    print(label,'%.2fs'%(time.time()-t),[(e.get('name'),e.get('isConfigured'),[ip.get('ipv4') for ip in e.get('ipAddresses',[])]) for e in r.json()['rows']])
