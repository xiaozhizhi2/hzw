# -*- coding: utf-8
import requests, json, uuid
BASE='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*","Content-Type":"application/json"}
NODE='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
ORG='a7666b85-6622-4635-a228-ac3a227c6b61'
ETH0='eb131a11-f93d-4b76-a236-a213a04fd2e1'
PATH={'id':'e75f9603-74e3-45bd-b2cd-c4d5671ebb26','name':'VPN96fe','pathId':1}
APPS=[('95e6e068-aab0-4aa5-aed4-3f4529786128','fqdn'),
      ('a9de688d-aa5e-45f5-bd22-f3a9e19a3d96','subent')]
rules=[]
for i,(aid,nm) in enumerate(APPS,1):
    rules.append({"path":PATH,"ruleId":i,"application":{"id":aid,"name":nm},
                  "sourceSubnets":[],"subscriberGroup":f"subscriber_{uuid.uuid4().hex[:12]}",
                  "tcpAcceleration":{"enabled":False,"isInUse":False}})
body={"id":str(uuid.uuid4()),"name":"CUSDWN_TDPolicy_20261116","type":"NAC",
      "rules":rules,"priority":1010,
      "inboundInterfaces":[{"id":ETH0,"name":"eth0","bizType":"InterfaceEthernet"}],
      "isAllInboundInterface":False,"isLocalInboundInterface":False,
      "subscriberGroupMapping":[{"name":x["subscriberGroup"],"ipRangeList":[]} for x in rules]}
r=requests.post(f'{BASE}/config/nodes/{NODE}/enet-smartpaths/policies',headers=H,json=[body],timeout=30)
print('POST status',r.status_code)
print(r.text[:1500])
g=requests.get(f'{BASE}/config/nodes/{NODE}/enet-smartpaths/policies',headers=H,timeout=20)
print('GET after:',g.text[:800])
