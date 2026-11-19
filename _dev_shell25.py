import requests
B='http://172.17.9.194:3000'; SN='0S6M1M1AEXJGA'
for p in (f'/enetos/v1/nodes/{SN}/config',f'/enetos/v1/nodes/{SN}/running-config',f'/enetos/v1/nodes/{SN}/config/system'):
    r=requests.get(B+p,timeout=30)
    print(p,r.status_code,r.text[:600].replace('\n',' '))
