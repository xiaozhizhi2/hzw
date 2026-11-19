import requests, json, datetime, time
CU='http://172.17.9.192:9213/enetxus/cu-sdwan/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
def env(b,p):
    now=datetime.datetime.now().strftime('%Y%m%d%H%M%S')
    return {'Request':{'BusiCode':b,'BusiParams':p},'PubInfo':{'TransactionId':'AX'+now,'ClientSysID':'SDWAN','TransactionTime':datetime.datetime.now().strftime('%Y%m%d %H%M%S')}}
def base(rid,**kw):
    d={'RequestID':rid,'boxSerNum':'0S6N8W23YXJ5N','custVPNID':'9020',
       'gwDevID':'172.17.12.15','portName':'eth1','vlanId':3020,
       'localIp':'10.202.254.9/30','peerIp':'10.202.254.10/30',
       'vxlanSrcIp':'100.149.10.19','vxlanDstIp':'100.94.10.218',
       'lanRouteList':['10.202.10.0/24'],'vpnBandWidth':100}
    d.update(kw); return d
cases={
 'A_vxlan_mismatch': base('261111000000020',vxlanSrcIp='1.1.1.1',vxlanDstIp='1.1.1.1'),
 'B_ip_conflict': base('261111000000021',localIp='10.208.188.2/30'),
 'C_lan_conflict': base('261111000000022',lanRouteList=['10.208.188.0/30']),
}
for name,box in cases.items():
    r=requests.post(CU+'/sharedbox/add',headers=H,json=env('IO_AddShareBOXRes',{'BOXResList':[box]}),timeout=30)
    print(name,'accepted',r.json()['Response']['RetInfo']['RetList'][0]['intfStatus'])
# run job (long timeout)
try:
    r=requests.post(CU+'/internal/job/share-box/logs',json={},timeout=120)
    print('job',r.status_code,r.text[:80])
except Exception as e:
    print('job err',e)
ids=[b['RequestID'] for b in cases.values()]
r=requests.post(CU+'/sharedbox/resultquery',headers=H,json=env('IO_QueryShareBOXResult',{'RequestIds':ids}),timeout=30)
for x in r.json()['Response']['RetInfo']['RetList']:
    print(x['RequestID'],'processID=',x['processID'])
