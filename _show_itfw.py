import json
d=json.load(open(r'D:\cbc\hzw\_ref_cbgw15.json',encoding='utf-8'))
print(json.dumps(d['listNodeInterfaceFirewalls']['rows'][0],ensure_ascii=False,indent=1))
