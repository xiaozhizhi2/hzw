import sys, json
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api import mgr
NEW='394cd95a-3ab3-46be-8e93-dd136915b53a'
ref=json.load(open(r'D:\cbc\hzw\_ref_cbgw15.json',encoding='utf-8'))

bodies=[]
for x in ref['listNodeFirewalls']['rows']:
    bodies.append({
      'nodeId':NEW,'organizationId':'695d02da-e695-469d-b193-ad71e281484c',
      'name':x['name'],'description':x.get('description'),
      'recommendTypeList':x.get('recommendTypeList'),'rules':x['rules'],
    })
print('creating firewalls',[b['name'] for b in bodies])
resp=mgr.createNodeFirewall('',NEW,[201],request_body=bodies)
print('resp',resp)
for x in mgr.listNodeFirewalls('',NEW,[200]).get('rows',[]):
    print(' ',x['name'],len(x['rules']))
