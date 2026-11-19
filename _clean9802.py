# -*- coding: utf-8
import sys, uuid, time, requests
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
node='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
cl=SharedBoxClient(timeout=30)
rd='AT'+uuid.uuid4().hex[:9]
cl.delete([{"RequestID":rd,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":"9802"}])
print('del9802',cl.wait_terminal(rd,timeout=180)['processID'])
# 等同步
end=time.time()+240
while time.time()<end:
    s=requests.get(f'{MGR}/nodes/{node}',headers=H,timeout=20).json().get('syncState')
    if s=='Synchronized': print('synced'); break
    time.sleep(5)
print('routes',[(r['id'],[rt['route'] for rt in r['routes']]) for r in requests.get(f'{MGR}/config/nodes/{node}/routes',headers=H,timeout=20).json()['rows']])
print('shapers',[s['name'] for s in requests.get(f'{MGR}/config/nodes/{node}/qos/shaper-policies',headers=H,timeout=20).json()['rows']])
