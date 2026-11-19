import requests, sys
sys.path.append(r"D:\cbc\enet-v2-internal-supporting-tools\automate_test")
import config
MGR=config.MGR_BASE_URL
node="01df4d8e-e4c7-4660-96c8-bd04c07ff963"
dev="90746bde-f9ad-43b7-9b17-a1880beee3cc"
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
for body in [
  [{"id":node,"resetConfig":False,"deviceId":dev}],
  [{"id":node,"resetConfig":False,"deviceId":dev,"nodeId":node}],
]:
    r=requests.delete(f"{MGR}/nodes/device-binding",json=body,headers=H,timeout=60)
    print(r.status_code,r.text[:300])
# verify node no longer has device
r=requests.get(f"{MGR}/nodes/{node}",headers=H,timeout=30)
j=r.json()
print("node deviceId after:",j.get("deviceId"),"bindingState:",j.get("bindingState"))
