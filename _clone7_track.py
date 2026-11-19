import sys, json
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api import mgr
NEW='394cd95a-3ab3-46be-8e93-dd136915b53a'
ORG='695d02da-e695-469d-b193-ad71e281484c'
itfs={x['fullName']:x['id'] for x in mgr.listInterfaceEthernet('',NEW,[200])['rows']}

# 仅创建 track 102（自包含）；track 101 依赖连接生成的接口，暂缓
body=[{
  'nodeId':NEW,'organizationId':ORG,'trackId':102,'ipFamily':'IPv4','updateVpn':None,
  'description':None,'remoteIp':'100.1.0.22',
  'outgoingInterface':{'id':itfs['eth0'],'address':None,'name':'eth0'},
  'sourceInterface':None,'gateway':'100.1.0.1','interval':15,'intervalUnit':'s',
  'multiplier':3,'shutdown':False,'autoCreate':False,'trackStatus':None,
}]
resp=mgr.createNodeTrack('',NEW,[201,200],request_body=body)
print('resp',resp)
for x in mgr.listNodeTrack('',NEW,[200])['rows']:
    print('track',x['trackId'],x['remoteIp'],x['outgoingInterface']['name'])
