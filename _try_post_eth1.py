import sys, requests
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
import config; config.MGR_OUT_BASE_URL=config.MGR_BASE_URL
from lib.api import mgr
GW='394cd95a-3ab3-46be-8e93-dd136915b53a'
body=[{'name':'eth1','fullName':'eth1','vlan':None,'bizType':'InterfaceEthernet','wlType':None,
       'description':None,'mtu':None,'ipFamily':None,'rate':{'in':0,'out':0,'direction':None},
       'tcpMss':None,'circuitId':None,'vrf':{'name':'default','id':None},'firewall':None,
       'isConfigured':True,'ipAddresses':[]}]
try:
    print('POST',mgr.createInterfaceEthernet('',GW,[200,201],request_body=body))
except Exception as e: print('POST failed',str(e)[:300])
e=next(x for x in mgr.listInterfaceEthernet('',GW,[200])['rows'] if x['fullName']=='eth1')
print('eth1 isConfigured now:',e['isConfigured'],'wlType=',e['wlType'])
