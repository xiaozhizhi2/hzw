import sys, requests, datetime
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
import config; config.MGR_OUT_BASE_URL=config.MGR_BASE_URL
from lib.api import mgr
CU='http://172.17.9.192:9213/enetxus/cu-sdwan/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
def env(b,p):
    now=datetime.datetime.now().strftime('%Y%m%d%H%M%S')
    return {'Request':{'BusiCode':b,'BusiParams':p},'PubInfo':{'TransactionId':'AX'+now,'ClientSysID':'SDWAN','TransactionTime':now}}
GW='394cd95a-3ab3-46be-8e93-dd136915b53a'
eth1=next(x for x in mgr.listInterfaceEthernet('',GW,[200])['rows'] if x['fullName']=='eth1')
body={'name':'eth1','fullName':'eth1','vlan':None,'bizType':'InterfaceEthernet','wlType':'WAN',
      'description':None,'mtu':1500,'ipFamily':'IPv4','rate':{'in':0,'out':0,'direction':None},
      'tcpMss':None,'circuitId':None,'vrf':{'name':'default','id':None},'firewall':None,
      'isConfigured':True,'ipAddresses':[]}
try:
    mgr.updateInterfaceEthernet('',GW,eth1['id'],[200],request_body=body)
    print('eth1 updated, isConfigured=',next(x for x in mgr.listInterfaceEthernet('',GW,[200])['rows'] if x['fullName']=='eth1')['isConfigured'])
except Exception as e: print('update failed',e)
rid='261112000000033'
box={'RequestID':rid,'boxSerNum':'0S6M1M1AEXJGA','custVPNID':'9303','gwDevID':'172.17.12.26',
     'portName':'eth0','vlanId':3203,'localIp':'10.223.0.1/30','peerIp':'10.223.0.2/30',
     'vxlanSrcIp':'100.149.10.19','vxlanDstIp':'100.94.10.218','lanRouteList':['10.223.10.0/24'],'vpnBandWidth':100}
print('add',requests.post(CU+'/sharedbox/add',headers=H,json=env('IO_AddShareBOXRes',{'BOXResList':[box]}),timeout=30).json()['Response']['RetInfo']['RetList'])
try: print('job',requests.post(CU+'/internal/job/share-box/logs',json={},timeout=120).text[:50])
except Exception as e: print('job err',e)
print('result',requests.post(CU+'/sharedbox/resultquery',headers=H,json=env('IO_QueryShareBOXResult',{'RequestIds':[rid]}),timeout=20).json()['Response']['RetInfo']['RetList'])
