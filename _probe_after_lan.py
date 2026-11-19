# -*- coding: utf-8
import sys, requests, uuid
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient, PROCESS_SUCCESS
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
node='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
print('mgr routes:',[(r['id'],[rt['route'] for rt in r['routes']]) for r in requests.get(f'{MGR}/config/nodes/{node}/routes',headers=H,timeout=20).json()['rows']])
print('mgr shapers:',[s['name'] for s in requests.get(f'{MGR}/config/nodes/{node}/qos/shaper-policies',headers=H,timeout=20).json()['rows']])
# 直接发一个全新 add（模拟 E2E，独立网段）
cl=SharedBoxClient(timeout=30)
rid='AT'+uuid.uuid4().hex[:9]
box={"RequestID":rid,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":"9777","gwDevID":"172.17.12.26",
 "portName":"eth0","vlanId":3077,"localIp":"10.250.77.1/30","peerIp":"10.250.77.2/30",
 "vxlanSrcIp":"100.149.10.19","vxlanDstIp":"100.94.10.218","lanRouteList":["10.251.77.0/24"],"vpnBandWidth":100}
cl.add([box])
item=cl.wait_terminal(rid,timeout=180)
print('NEW add processID=',item['processID'],'resCode=',item.get('resCode'),'msg=',item.get('resmsg'))
