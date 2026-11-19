import pymysql, requests
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT status,description FROM cu_request_log WHERE request_id=%s",('AT794464108',))
print('log',cur.fetchone()); c.close()
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for nm,node in [('cpe01','3aecda28-5610-4aee-83cf-a0c31215e24d'),('cpegw','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    d=requests.get(f'{MGR}/config/nodes/{node}/interfaces/ethernets',headers=H,timeout=30).json()
    print(nm,'total',d.get('total'),[r.get('fullName') for r in d['rows']])
