import requests, sys
sys.path.append(r"D:\cbc\enet-v2-internal-supporting-tools\automate_test")
import config
base=config.MGR_BASE_URL
N="01df4d8e-e4c7-4660-96c8-bd04c07ff963"
h={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
def g(p):
    r=requests.get(f"{base}/config/nodes/{N}/{p}",headers=h,timeout=60)
    return r.status_code,r.json() if r.headers.get('content-type','').startswith('application/json') else r.text
for p in ("interfaces/ethernets","enet-smartpaths/applications","vrf","routes"):
    c,d=g(p)
    if isinstance(d,dict) and 'rows' in d:
        print(p,c,"rows=",[ (x.get('name'),x.get('appType')) for x in d['rows']])
    elif isinstance(d,list):
        print(p,c,"list=",len(d))
    else:
        print(p,c,str(d)[:120])
r=requests.get(f"{base}/nodes/{N}/tags",headers=h,timeout=60)
print("tags:",[(x['key'],x['value']) for x in r.json().get('rows',[])])
