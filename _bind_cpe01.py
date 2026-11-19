import requests, sys
sys.path.append(r"D:\cbc\enet-v2-internal-supporting-tools\automate_test")
import config
base=config.MGR_BASE_URL
NEW_NODE="01df4d8e-e4c7-4660-96c8-bd04c07ff963"
DEV="90746bde-f9ad-43b7-9b17-a1880beee3cc"
headers={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
body=[{"id":NEW_NODE,"resetConfig":False,"deviceId":DEV}]
r=requests.post(f"{base}/nodes/device-binding",json=body,headers=headers,timeout=60)
print(r.status_code,r.text[:400])
