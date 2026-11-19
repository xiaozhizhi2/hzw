import requests, sys
sys.path.append(r"D:\cbc\enet-v2-internal-supporting-tools\automate_test")
import config
MGR=config.MGR_BASE_URL
dev="90746bde-f9ad-43b7-9b17-a1880beee3cc"
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
r=requests.delete(f"{MGR}/dm/devices/{dev}",headers=H,timeout=60)
print("delete mgr device:",r.status_code,r.text[:400])
r=requests.get(f"{MGR}/dm/devices/{dev}",headers=H,timeout=30)
print("get after:",r.status_code,r.text[:300])
