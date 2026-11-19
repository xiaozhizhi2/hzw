import requests, time, json
B='http://172.17.9.194:3000'; SN='0S6M1M1M1AEXJGA'
for i in range(18):
    try:
        d=requests.get(B+'/management/v1/nodes/connection-info',timeout=20).json()
        c=d['data']['activeNodeConnections'].get(SN)
    except Exception as e: c=None
    print(i,'UP' if c else 'down', json.dumps(c,ensure_ascii=False)[:100] if c else '')
    if c: break
    time.sleep(10)
