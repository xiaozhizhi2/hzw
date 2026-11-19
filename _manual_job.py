import requests, time
SD='http://172.17.9.192:9213/enetxus/cu-sdwan/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*','Content-Type':'application/json'}
r=requests.post(SD+'/internal/job/share-box/logs',json={},headers=H,timeout=120)
print('job:',r.status_code,r.text[:200])
