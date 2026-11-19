import requests, time, json
B='http://172.17.9.194:3000'; SN='0S6M1M1M1AEXJGA'
for i in range(6):
    d=requests.get(B+'/management/v1/nodes/connection-info',timeout=30).json()
    c=d['data']['activeNodeConnections'].get(SN)
    print(i, 'UP' if c else 'down', json.dumps(c,ensure_ascii=False)[:120] if c else '')
    if c: break
    time.sleep(10)
