import requests, sys
sys.path.append(r"D:\cbc\enet-v2-internal-supporting-tools\automate_test")
import config
base=config.MGR_BASE_URL
headers={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
r=requests.get(f"{base}/nodes?pageNum=1&pageSize=50",headers=headers,timeout=60)
for n in r.json().get("rows",[]):
    if "sharedcpe01" in n.get("name","") or "sharedcpe" in n.get("name",""):
        print(n.get("id"),n.get("name"),n.get("organizationId"),n.get("isDeleted"))
