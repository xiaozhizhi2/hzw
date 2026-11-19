import requests, sys
sys.path.append(r"D:\cbc\enet-v2-internal-supporting-tools\automate_test")
import config
base=config.MGR_BASE_URL
node_id="3aecda28-5610-4aee-83cf-a0c31215e24d"
dev_id="90746bde-f9ad-43b7-9b17-a1880beee3cc"
headers={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
for body in [
  [{"id":node_id,"resetConfig":False,"deviceId":dev_id}],
  [{"id":node_id,"resetConfig":False,"deviceId":dev_id,"nodeId":node_id}],
]:
    r=requests.delete(f"{base}/nodes/device-binding",json=body,headers=headers,timeout=60)
    print(r.status_code, r.text[:300])
