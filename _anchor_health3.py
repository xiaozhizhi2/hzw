import requests, json
B='http://172.17.9.194:3000'
d=requests.get(B+'/management/v1/nodes/connection-info',timeout=30).json()
conns=d['data']['activeNodeConnections']
for sn in ('0S6M1M1M1AEXJGA','0S6N8W23YXJ5N'):
    print(sn, j_dump:=json.dumps(conns.get(sn),ensure_ascii=False))
print('total active:',len(conns))
