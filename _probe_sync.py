import requests
M='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
N='01df4d8e-e4c7-4660-96c8-bd04c07ff963'
for m,p in (('POST',f'/nodes/{N}/sync'),('POST',f'/nodes/{N}/operations'),('POST',f'/nodes/{N}/conf-sync'),('POST',f'/nodes/{N}/synservice')):
    try:
        r=requests.request(m,M+p,headers=H,json={},timeout=15)
        print(m,p,r.status_code,r.text[:200])
    except Exception as e: print(m,p,'ERR',str(e)[:60])
