import requests, sys, json
sys.path.append(r"D:\cbc\enet-v2-internal-supporting-tools\automate_test")
import config
base=config.MGR_BASE_URL
dev_id="90746bde-f9ad-43b7-9b17-a1880beee3cc"
CU_FABRIC="a7666b85-6622-4635-a228-ac3a227c6b61"
headers={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
r=requests.get(f"{base}/dm/devices/{dev_id}",headers=headers,timeout=60)
print("GET",r.status_code)
d=r.json()
print("keys:",list(d.keys()))
print("assignToOrgId:",d.get("assignToOrgId"),"ownerId:",d.get("ownerId"))
d["assignToOrgId"]=CU_FABRIC
r2=requests.put(f"{base}/dm/devices/{dev_id}",json=d,headers=headers,timeout=60)
print("PUT",r2.status_code,r2.text[:400])
