import requests, sys
sys.path.append(r"D:\cbc\enet-v2-internal-supporting-tools\automate_test")
import config
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
GR=config.GR_BASE_URL
gid="5808d2ee-d324-4861-ba63-4a1a147282a8"
r=requests.get(f"{GR}/devices/{gid}",headers=H,timeout=30)
print(r.status_code, r.text[:800])
