import requests, datetime, time
CU='http://172.17.9.192:9213/enetxus/cu-sdwan/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
def env(b,p):
    now=datetime.datetime.now().strftime('%Y%m%d%H%M%S')
    return {'Request':{'BusiCode':b,'BusiParams':p},'PubInfo':{'TransactionId':'AX'+now,'ClientSysID':'SDWAN','TransactionTime':now}}
rid='261112000000030'
box={'RequestID':rid,'boxSerNum':'0S6M1M1AEXJGA','custVPNID':'9300',
     'gwDevID':'172.17.12.26','portName':'eth0','vlanId':3200,
     'localIp':'10.220.0.1/30','peerIp':'10.220.0.2/30',
     'vxlanSrcIp':'100.149.10.19','vxlanDstIp':'100.94.10.218',
     'lanRouteList':['10.220.10.0/24'],'vpnBandWidth':100}
r=requests.post(CU+'/sharedbox/add',headers=H,json=env('IO_AddShareBOXRes',{'BOXResList':[box]}),timeout=30)
print('add:',r.json()['Response']['RetInfo']['RetList'])
try:
    r=requests.post(CU+'/internal/job/share-box/logs',json={},timeout=120)
    print('job',r.status_code,r.text[:80])
except Exception as e: print('job err',e)
r=requests.post(CU+'/sharedbox/resultquery',headers=H,json=env('IO_QueryShareBOXResult',{'RequestIds':[rid]}),timeout=20)
print('result:',r.json()['Response']['RetInfo']['RetList'])
