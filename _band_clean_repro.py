# -*- coding: utf-8
import sys, time
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
# add
ra='ATbr_add'
box={"RequestID":ra,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":"9701","gwDevID":"172.17.12.26",
 "portName":"eth0","vlanId":3071,"localIp":"10.250.71.1/30","peerIp":"10.250.71.2/30",
 "vxlanSrcIp":"100.149.10.19","vxlanDstIp":"100.94.10.218","lanRouteList":["10.251.71.0/24"],"vpnBandWidth":100}
cl.add([box]); cl.wait_terminal(ra,timeout=200); print('add done')
# wait synchronized
for _ in range(40):
    n=cl.query_one(ra)
    import requests
    H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
    ss=requests.get('http://172.17.9.192:9205/enetxus/mgr/v2/nodes/eccb19cd-9fba-4b2d-a98d-6905ee375a11',headers=H,timeout=20).json()['syncState']
    if ss=='Synchronized': print('synced'); break
    time.sleep(5)
# band update
rb='ATbr_band'
cl.update_band([{"RequestID":rb,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":"9701","vpnBandWidth":300}])
t0=time.time()
while time.time()-t0<200:
    print('t+%.0fs'%(time.time()-t0),cl.db_status(rb))
    if cl.db_status(rb) in (1,3): break
    time.sleep(5)
