# -*- coding: utf-8
import sys, uuid, time, requests
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
node='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
print('syncState before',requests.get(f'{MGR}/nodes/{node}',headers=H,timeout=20).json().get('syncState'))
print('routes before',[(r['id'],[rt['route'] for rt in r['routes']]) for r in requests.get(f'{MGR}/config/nodes/{node}/routes',headers=H,timeout=20).json()['rows']])
cl=SharedBoxClient(timeout=30)
def mk(rid,vpn,vlan,lan,lanip):
    return {"RequestID":rid,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":str(vpn),"gwDevID":"172.17.12.26",
     "portName":"eth0","vlanId":vlan,"localIp":f"10.250.{lanip}.1/30","peerIp":f"10.250.{lanip}.2/30",
     "vxlanSrcIp":"100.149.10.19","vxlanDstIp":"100.94.10.218","lanRouteList":[f"10.251.{lan}.0/24"],"vpnBandWidth":100}
# base add
r1='AT'+uuid.uuid4().hex[:9]; cl.add([mk(r1,9801,3801,81,81)])
print('base add',cl.wait_terminal(r1,timeout=180)['processID'])
# base delete（不 wait sync，模拟紧凑）
rd='AT'+uuid.uuid4().hex[:9]; cl.delete([{"RequestID":rd,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":"9801"}])
print('base del',cl.wait_terminal(rd,timeout=180)['processID'])
print('syncState right after del',requests.get(f'{MGR}/nodes/{node}',headers=H,timeout=20).json().get('syncState'))
# 立即新 add（全新网段，模拟 E2E）
r2='AT'+uuid.uuid4().hex[:9]; cl.add([mk(r2,9802,3802,82,82)])
it=cl.wait_terminal(r2,timeout=180)
print('NEW add (compact)',it['processID'],it.get('resmsg'))
