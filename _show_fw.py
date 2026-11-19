import json
d=json.load(open(r'D:\cbc\hzw\_ref_cbgw15.json',encoding='utf-8'))
for x in d['listNodeFirewalls']['rows']:
    print(x['name'],'keys',list(x.keys()),'rec',x.get('recommendTypeList'),'rules',len(x['rules']))
print('\n--- one rule sample ---')
print(json.dumps(d['listNodeFirewalls']['rows'][0]['rules'][0],ensure_ascii=False,indent=1))
