import requests, datetime, threading, time
CU='http://172.17.9.192:9213/enetxus/cu-sdwan/v2'
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
def env(b,p):
    now=datetime.datetime.now().strftime('%Y%m%d%H%M%S')
    return {'Request':{'BusiCode':b,'BusiParams':p},'PubInfo':{'TransactionId':'AX'+now,'ClientSysID':'SDWAN','TransactionTime':now}}
rid='261112000000031'
box={'RequestID':rid,'boxSerNum':'0S6M1M1AEXJGA','custVPNID':'9301',
     'gwDevID':'172.17.12.26','portName':'eth0','vlanId':3201,
     'localIp':'10.221.0.1/30','peerIp':'10.221.0.2/30',
     'vxlanSrcIp':'100.149.10.19','vxlanDstIp':'100.94.10.218',
     'lanRouteList':['10.221.10.0/24'],'vpnBandWidth':100}
seen=set()
def poll():
    gw='394cd95a-3ab3-46be-8e93-dd136915b53a'
    for _ in range(40):
        try:
            r=requests.get(f'{MGR}/config/nodes/{gw}/interfaces/ethernets',headers=H,timeout=10)
            for x in r.json()['rows']:
                fn=x['fullName']
                if '3201' in fn and fn not in seen:
                    seen.add(fn); print('POP partial appeared:',fn,[ip.get('ipv4') for ip in x['ipAddresses']])
        except Exception: pass
        time.sleep(1)
t=threading.Thread(target=poll); t.start()
r=requests.post(CU+'/sharedbox/add',headers=H,json=env('IO_AddShareBOXRes',{'BOXResList':[box]}),timeout=30)
print('add:',r.json()['Response']['RetInfo']['RetList'])
try:
    r=requests.post(CU+'/internal/job/share-box/logs',json={},timeout=120)
    print('job',r.status_code,r.text[:60])
except Exception as e: print('job err',e)
t.join()
r=requests.post(CU+'/sharedbox/resultquery',headers=H,json=env('IO_QueryShareBOXResult',{'RequestIds':[rid]}),timeout=20)
print('result:',r.json()['Response']['RetInfo']['RetList'])
print('partials seen:',seen)
