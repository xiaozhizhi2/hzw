import json
d=json.load(open(r'D:\cbc\hzw\_ref_cbgw15.json',encoding='utf-8'))

print('=== full routes ===')
for x in d['listNodeRoutes']['rows']:
    print('VRF',(x.get('vrf') or {}).get('name'))
    for r in x.get('routes',[]):
        print('  ',json.dumps(r,ensure_ascii=False))

print('\n=== Track full ===')
for x in d['listNodeTrack']['rows']:
    print(json.dumps(x,ensure_ascii=False,indent=1))

print('\n=== Connection protocols ===')
for x in d['listConnectionProtocol']['rows']:
    print(x.get('name'),'| type',x.get('type'),'| keys',list(x.keys()))
