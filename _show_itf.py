import json
d=json.load(open(r'D:\cbc\hzw\_ref_cbgw15.json',encoding='utf-8'))
rows=d['listInterfaceEthernet']['rows']
# 打印 base eth0 和一个子接口 eth1.188 的完整结构
for x in rows:
    if x.get('fullName') in ('eth0','eth1.188'):
        print(json.dumps(x,ensure_ascii=False,indent=1))
        print('====')
