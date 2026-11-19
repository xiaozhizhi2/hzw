import requests, sys
sys.path.append(r"D:\cbc\enet-v2-internal-supporting-tools\automate_test")
import config
base=config.MGR_BASE_URL
node_id="3aecda28-5610-4aee-83cf-a0c31215e24d"
headers={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
r=requests.delete(f"{base}/nodes/{node_id}",headers=headers,timeout=60)
print(r.status_code, r.text[:500])
