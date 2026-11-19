import json
d=json.load(open(r'D:\cbc\hzw\_ref_cbgw15.json',encoding='utf-8'))
rows=d['listConnectionProtocol']['rows']
print('count',len(rows))
from collections import Counter
print(Counter(x.get('type') for x in rows))
print(json.dumps(rows[0],ensure_ascii=False,indent=1)[:2500])
