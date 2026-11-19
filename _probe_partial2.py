import requests, datetime, threading, time
CU='http://172.17.9.192:9213/enetxus/cu-sdwan/v2'
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
def env(b,p):
    now=datetime.datetime.now().strftime('%Y%m%d%H%M%S')
    return {'Request':{'BusiCode':b,'BusiParams':p},'PubInfo':{'TransactionId':'AX'+now,'ClientSysID':'SDWAN','TransactionTime':now}}
rid='261112000000032'
box={'RequestID':rid,'boxSerNum':'0S6M1M1AEXJGA','custVPNID':'9302',
     'gwDevID':'172.17.12.26','portName':'eth0','vlanId':3202,
     'localIp':'10.222.0.1/30','peerIp':'10.222.0.2/30',
     'vxlanSrcIp':'100.149.10.19','vxlanDstIp':'100.94.10.218',
     'lanRouteList':['10.222.10.0/24'],'vpnBandWidth':100}
seen=[]
def poll():
    nodes={'cpe01':'3aecda28-5610-4aee-83cf-a0c31215e24d','cpegw':'394cd95a-3ab3-46be-8e93-dd136915b53a'}
    for _ in range(40):
        for nm,nid in nodes.items():
            try:
                r=requests.get(f'{MGR}/config/nodes/{nid}/interfaces/ethernets',headers=H,timeout=10)
                for x in r.json()['rows']:
                    if '3202' in x['fullName']:
                        seen.append((nm,x['fullName']))
            except Exception: pass
        time.sleep(1)
t=threading.Thread(target=poll); t.start()
requests.post(CU+'/sharedbox/add',headers=H,json=env('IO_AddShareBOXRes',{'BOXResList':[box]}),timeout=30)
try: print('job',requests.post(CU+'/internal/job/share-box/logs',json={},timeout=120).text[:50])
except Exception as e: print('err',e)
t.join()
print('partials:',sorted(set(seen)))
r=requests.post(CU+'/sharedbox/resultquery',headers=H,json=env('IO_QueryShareBOXResult',{'RequestIds':[rid]}),timeout=20)
print('result:',r.json()['Response']['RetInfo']['RetList'])
