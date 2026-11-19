import requests, json, sys
sys.path.append(r"D:\cbc\enet-v2-internal-supporting-tools\automate_test")
import config
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
MGR=config.MGR_BASE_URL
GR=config.GR_BASE_URL
DEVID="90746bde-f9ad-43b7-9b17-a1880beee3cc"
SN="0S6M1M1M1AEXJGA"
r=requests.get(f"{MGR}/dm/devices/{DEVID}",headers=H,timeout=30)
print("mgr dm device:",r.status_code)
if r.status_code==200:
    d=r.json()
    print(json.dumps({k:d.get(k) for k in ("id","serialNum","deviceId","deviceName","taskState","assignToOrgId","ownerId","controllerId","templateId")},ensure_ascii=False))
# GR: enumerate and find SN
print("=== GR ===")
for ep in (f"/devices/{SN}", f"/devices?deviceId={SN}"):
    rr=requests.get(GR+ep,headers=H,timeout=30)
    print(ep,rr.status_code,rr.text[:400])
