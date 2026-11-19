import sys, requests
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
import config; config.MGR_OUT_BASE_URL=config.MGR_BASE_URL
from lib.api import mgr
GW='394cd95a-3ab3-46be-8e93-dd136915b53a'
rows=mgr.listInterfaceEthernet('',GW,[200])['rows']
eth1=next(x for x in rows if x['fullName']=='eth1')
body={'name':'eth1','fullName':'eth1','vlan':None,'bizType':'InterfaceEthernet','wlType':None,
      'description':None,'mtu':None,'ipFamily':None,'rate':{'in':0,'out':0,'direction':None},
      'tcpMss':None,'circuitId':None,'vrf':{'name':'default','id':None},'firewall':None,
      'isConfigured':True,'ipAddresses':[]}
mgr.updateInterfaceEthernet('',GW,eth1['id'],[200],request_body=body)
rows=mgr.listInterfaceEthernet('',GW,[200])['rows']
e=next(x for x in rows if x['fullName']=='eth1')
print('eth1 isConfigured now:',e['isConfigured'])
