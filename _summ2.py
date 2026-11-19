import json
d=json.load(open(r'D:\cbc\hzw\_ref_cbgw15.json',encoding='utf-8'))

print('=== fullName of eth interfaces ===')
for x in d['listInterfaceEthernet']['rows']:
    print(json.dumps({k:x.get(k) for k in ['name','fullName','vlan','bizType','wlType','description']},ensure_ascii=False))

print('\n=== Connections (first 2 full) ===')
for x in d['listConnection']['rows'][:2]:
    print(json.dumps(x,ensure_ascii=False,indent=1)[:2500])
    print('---')
