import json
d=json.load(open(r'D:\cbc\hzw\_ref_cbgw15.json',encoding='utf-8'))
c=d['listConnection']['rows'][0]
print(json.dumps(c,ensure_ascii=False,indent=1)[:3500])
