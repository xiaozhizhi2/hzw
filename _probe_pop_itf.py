import sys, json
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
import config; config.MGR_OUT_BASE_URL=config.MGR_BASE_URL
from lib.api import mgr
GW='394cd95a-3ab3-46be-8e93-dd136915b53a'
body=[{
 'name':'eth1','fullName':'eth1.3200','vlan':3200,'bizType':'InterfaceEthernet',
 'wlType':'WAN','description':'CU9300 eth1.3200','mtu':1500,'ipFamily':'IPv4',
 'rate':{'in':0,'out':100,'direction':'Out'},'tcpMss':None,'circuitId':None,
 'vrf':{'name':'default','id':None},'firewall':None,'isConfigured':True,
 'ipAddresses':[{'ipFamily':'IPv4','servingPublicAddress':None,'ipv4':'10.220.0.2/30',
   'ipv4External':None,'ipv6':None,'ipv6External':None,'defaultRouteV4':None,'defaultRouteV6':None}],
}]
try:
    r=mgr.createInterfaceEthernet('',GW,[201],request_body=body)
    print('create OK',r)
except Exception as e:
    print('create FAILED',e)
rows=mgr.listInterfaceEthernet('',GW,[200]).get('rows',[])
target=[x for x in rows if x['fullName']=='eth1.3200']
print('now exists:',[(x['fullName'],[ip.get('ipv4') for ip in x['ipAddresses']]) for x in target])
# cleanup
for x in target:
    print('delete',mgr.deleteInterfaceEthernet('',GW,x['id'],[200,204]))
