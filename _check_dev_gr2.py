import requests, json, sys
sys.path.append(r"D:\cbc\enet-v2-internal-supporting-tools\automate_test")
import config
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
MGR=config.MGR_BASE_URL
GR=config.GR_BASE_URL
DEVID="90746bde-f9ad-43b7-9b17-a1880beee3cc"
SN="0S6M1M1M1AEXJGA"
d=requests.get(f"{MGR}/dm/devices/{DEVID}",headers=H,timeout=30).json()
print("mgr dm keys:",list(d.keys()))
print(json.dumps(d,ensure_ascii=False)[:1500])
print("=== GR find by deviceSn ===")
found=None
page=1
while True:
    r=requests.get(f"{GR}/devices?pageNum={page}&pageSize=200",headers=H,timeout=30)
    j=r.json(); rows=j.get("rows",[])
    if not rows: break
    for x in rows:
        if x.get("deviceSn")==SN: found=x
    if found: break
    if page*200 >= j.get("total",0): break
    page+=1
if found:
    print(json.dumps({k:found.get(k) for k in ("id","deviceSn","deviceType","model","state","deviceName")},ensure_ascii=False))
else:
    print("GR: no device with SN",SN)
