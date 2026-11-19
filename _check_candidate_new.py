import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
NEW='01df4d8e-e4c7-4660-96c8-bd04c07ff963'
r=requests.get(f'{MGR}/config/nodes/{NEW}/candidate',headers=H,timeout=30)
print("candidate:",r.status_code,len(r.text),"bytes")
t=r.text
# 关键配置是否出现
for kw in ('172.17.12.25','set interfaces ethernet eth0','sxt'):
    print(kw, kw in t)
