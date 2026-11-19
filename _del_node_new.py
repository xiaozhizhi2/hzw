import requests, sys
sys.path.append(r"D:\cbc\enet-v2-internal-supporting-tools\automate_test")
import config
MGR=config.MGR_BASE_URL
node="01df4d8e-e4c7-4660-96c8-bd04c07ff963"
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
r=requests.delete(f"{MGR}/nodes/{node}",headers=H,timeout=60)
print("delete node:",r.status_code,r.text[:400])
# verify
r=requests.get(f"{MGR}/nodes/{node}",headers=H,timeout=30)
print("get node after:",r.status_code,r.text[:300])
