import requests
for url in ['http://172.17.9.194:3000/','http://172.17.9.194:3000/restconf','http://172.17.9.194:3000/api']:
    try:
        r=requests.get(url,timeout=8); print(url,r.status_code,r.text[:120].replace('\n',' '))
    except Exception as e: print(url,'ERR',str(e)[:60])
