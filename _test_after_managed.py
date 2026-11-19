import requests, datetime
CU='http://172.17.9.192:9213/enetxus/cu-sdwan/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
def env(b,p):
    now=datetime.datetime.now().strftime('%Y%m%d%H%M%S')
    return {'Request':{'BusiCode':b,'BusiParams':p},'PubInfo':{'TransactionId':'AX'+now,'ClientSysID':'SDWAN','TransactionTime':now}}
rid='261112000000035'
box={'RequestID':rid,'boxSerNum':'0S6M1M1AEXJGA','custVPNID':'9305','gwDevID':'172.17.12.26',
     'portName':'eth0','vlanId':3205,'localIp':'10.225.0.1/30','peerIp':'10.225.0.2/30',
     'vxlanSrcIp':'100.149.10.19','vxlanDstIp':'100.94.10.218','lanRouteList':['10.225.10.0/24'],'vpnBandWidth':100}
print('add',requests.post(CU+'/sharedbox/add',headers=H,json=env('IO_AddShareBOXRes',{'BOXResList':[box]}),timeout=30).json()['Response']['RetInfo']['RetList'])
try: print('job',requests.post(CU+'/internal/job/share-box/logs',json={},timeout=150).text[:50])
except Exception as e: print('job err',e)
print('result',requests.post(CU+'/sharedbox/resultquery',headers=H,json=env('IO_QueryShareBOXResult',{'RequestIds':[rid]}),timeout=20).json()['Response']['RetInfo']['RetList'])
