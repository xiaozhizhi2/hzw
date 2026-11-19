# -*- coding: utf-8
import sys, pymysql, json, requests
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
# cu_cpe_vpn JSON now
db=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=db.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT port_conf,vpn_conf,route_conf,smp_conf FROM cu_cpe_vpn WHERE id='ff2bfa67-8bf7-4f5b-b35d-71e1e095c31a'")
r=cur.fetchone()
for k in r:
    print('###',k, r[k])
db.close()
# mgr shaper objects detail
BASE='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*","Content-Type":"application/json"}
NODE='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
for p in ['qos-shapers','qos/shapers','config/qos-shapers']:
    rr=requests.get(f'{BASE}/config/nodes/{NODE}/{p}',headers=H,timeout=20)
    print(rr.status_code,p, rr.text[:300])
