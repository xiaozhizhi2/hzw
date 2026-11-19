import requests, sys, json
sys.path.append(r"D:\cbc\enet-v2-internal-supporting-tools\automate_test")
import config
MGR=config.MGR_BASE_URL
GR=config.GR_BASE_URL
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
SN="0S6M1M1M1AEXJGA"
print("=== mgr nodes (sharedcpe) ===")
r=requests.get(f"{MGR}/nodes?pageNum=1&pageSize=200",headers=H,timeout=30)
for n in r.json().get("rows",[]):
    if "sharedcpe" in n.get("name",""):
        print(n.get("id"),n.get("name"),"org",n.get("organizationId"),"deleted",n.get("isDeleted"),"state",n.get("state"))
print("=== mgr device 90746bde ===")
r=requests.get(f"{MGR}/devices?pageNum=1&pageSize=200",headers=H,timeout=30)
for d in r.json().get("rows",[]):
    if d.get("id")=="90746bde-f9ad-43b7-9b17-a1880beee3cc" or d.get("serialNum")==SN or d.get("deviceId")==SN:
        print(json.dumps({k:d.get(k) for k in ("id","serialNum","deviceId","deviceName","taskState","assignToOrgId","controllerId")},ensure_ascii=False))
print("=== GR devices for SN ===")
for path in (f"/devices?deviceId={SN}",f"/devices?serialNum={SN}","/devices?pageNum=1&pageSize=200"):
    try:
        r=requests.get(GR+path,headers=H,timeout=30)
        if r.status_code==200:
            j=r.json()
            rows=j.get("rows") or j.get("data",{}).get("rows") or []
            for d in rows:
                if d.get("deviceId")==SN or d.get("serialNum")==SN:
                    print(json.dumps({k:d.get(k) for k in ("id","deviceId","serialNum","deviceName","state","enrollState")},ensure_ascii=False))
            if rows: break
    except Exception as e:
        print("gr err",path,e)
