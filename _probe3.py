import requests, json, datetime, time

MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
CU='http://172.17.9.192:9213/enetxus/cu-sdwan/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
CPEGW='394cd95a-3ab3-46be-8e93-dd136915b53a'
ORG='695d02da-e695-469d-b193-ad71e281484c'

# 1) create sxt_nni_ip tag
tag_body=[{'nodeId':CPEGW,'tags':[{'nodeId':CPEGW,'organizationId':ORG,
    'key':'sxt_nni_ip','value':'172.168.213.11','description':'auto test sxt nni ip'}]}]
r=requests.post(MGR+'/nodes/tags',headers=H,json=tag_body,timeout=20)
print('create tag',r.status_code,r.text[:200])
r=requests.get(f'{MGR}/nodes/{CPEGW}/tags',headers=H,timeout=20)
print('tags now:',[(x['key'],x['value']) for x in r.json()['rows']])

def env(b,p):
    now=datetime.datetime.now().strftime('%Y%m%d %H%M%S')
    return {'Request':{'BusiCode':b,'BusiParams':p},'PubInfo':{'TransactionId':'AX'+now.replace(' ',''),'ClientSysID':'SDWAN','TransactionTime':now}}

# 2) add with a gwDevID that does NOT resolve to a real POP node
box={'RequestID':'261111000000010','boxSerNum':'0S6N8W23YXJ5N','custVPNID':'9010',
     'gwDevID':'10.99.99.99','portName':'eth1','vlanId':3010,
     'localIp':'10.201.254.9/30','peerIp':'10.201.254.10/30',
     'vxlanSrcIp':'100.149.10.19','vxlanDstIp':'100.94.10.218',
     'lanRouteList':['10.201.10.0/24'],'vpnBandWidth':100}
r=requests.post(CU+'/sharedbox/add',headers=H,json=env('IO_AddShareBOXRes',{'BOXResList':[box]}),timeout=30)
print('add immediate:',r.json()['Response']['RetInfo']['RetList'])

# 3) run job
r=requests.post(CU+'/internal/job/share-box/logs',json={},timeout=30)
print('job',r.status_code,r.text[:100])
time.sleep(1)

# 4) query result
r=requests.post(CU+'/sharedbox/resultquery',headers=H,json=env('IO_QueryShareBOXResult',{'RequestIds':['261111000000010']}),timeout=20)
print('result:',r.json()['Response']['RetInfo']['RetList'])
