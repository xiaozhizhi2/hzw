import json
d=json.load(open(r'D:\cbc\hzw\_ref_cbgw15.json',encoding='utf-8'))
for x in d['listNodeTrack']['rows']:
    print(json.dumps(x,ensure_ascii=False,indent=1))
