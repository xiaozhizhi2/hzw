# -*- coding: utf-8
import requests, uuid, datetime
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*","Content-Type":"application/json"}
node='eccb19cd-9fba-4b2d-a98d-6905ee375a11'; vpn='9ab6'
def gj(p): return requests.get(f'{MGR}/{p}',headers=H,timeout=20).json()['rows']
path=next(p for p in gj(f'config/nodes/{node}/enet-smartpaths/paths') if p['name']==f'VPN{vpn}')
apps=gj(f'config/nodes/{node}/enet-smartpaths/applications')
eth0=next(e for e in gj(f'config/nodes/{node}/interfaces/ethernets') if e.get('fullName')=='eth0' and not e.get('vlan'))
rules,mappings=[],[]
for i,app in enumerate(apps,1):
    g=f"subscriber_{uuid.uuid4().hex[:12]}"
    rules.append({"path":{"id":path['id'],"name":path['name'],"pathId":path['pathId']},
                  "ruleId":i,"application":{"id":app['id'],"name":app['name']},
                  "sourceSubnets":[],"subscriberGroup":g,
                  "tcpAcceleration":{"enabled":False,"isInUse":False}})
    mappings.append({"name":g,"ipRangeList":[]})
body={"id":str(uuid.uuid4()),"name":f"CUSDWN_TDPolicy_{datetime.date.today():%Y%m%d}",
      "type":"NAC","rules":rules,"priority":1010,
      "inboundInterfaces":[{"id":eth0['id'],"name":"eth0","bizType":"InterfaceEthernet"}],
      "isAllInboundInterface":False,"isLocalInboundInterface":False,
      "subscriberGroupMapping":mappings}
r=requests.post(f'{MGR}/config/nodes/{node}/enet-smartpaths/policies',headers=H,json=[body],timeout=30)
print(r.status_code); print(r.text)
