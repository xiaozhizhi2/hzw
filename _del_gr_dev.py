import requests, sys
sys.path.append(r"D:\cbc\enet-v2-internal-supporting-tools\automate_test")
import config
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
MGR=config.MGR_BASE_URL
GR=config.GR_BASE_URL
mgr_dev="90746bde-f9ad-43b7-9b17-a1880beee3cc"
gr_dev="5808d2ee-d324-4861-ba63-4a1a147282a8"
r=requests.get(f"{MGR}/dm/devices/{mgr_dev}",headers=H,timeout=30)
print("mgr device get:",r.status_code)
# delete GR device
r=requests.delete(f"{GR}/devices/{gr_dev}",headers=H,timeout=60)
print("GR delete:",r.status_code,r.text[:400])
r=requests.get(f"{GR}/devices/{gr_dev}",headers=H,timeout=30)
print("GR get after:",r.status_code,r.text[:300])
