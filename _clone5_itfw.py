import sys, json
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api import mgr
NEW='394cd95a-3ab3-46be-8e93-dd136915b53a'
ORG='695d02da-e695-469d-b193-ad71e281484c'

# 新防火墙 id
fws={x['name']:x['id'] for x in mgr.listNodeFirewalls('',NEW,[200])['rows']}
# 新接口 id
itfs={x['fullName']:x['id'] for x in mgr.listInterfaceEthernet('',NEW,[200])['rows']}

body=[{
  'nodeId':NEW,'organizationId':ORG,
  'name':'WanFW-eth113',
  'firewall':{'id':fws['0WanFWLocal'],'name':'0WanFWLocal'},
  'interfaceBindings':[
    {'interfaceObject':{'id':itfs['eth1.13'],'address':None,'name':'eth1.13','bizType':'InterfaceEthernet'},
     'direction':'local'}
  ],
}]
resp=mgr.createNodeInterfaceFirewall('',NEW,[201],request_body=body)
print('resp',resp)
for x in mgr.listNodeInterfaceFirewalls('',NEW,[200])['rows']:
    print(' ',x['name'],[(b['interfaceObject']['name'],b['direction']) for b in x['interfaceBindings']])
