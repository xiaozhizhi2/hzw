import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
try:
    r=requests.get(f'{MGR}/nodes?pageSize=1',headers=H,timeout=15)
    print('mgr nodes',r.status_code)
    r=requests.get(f'{MGR}/nodes/exploration?ipaddress=172.17.12.26',headers=H,timeout=20)
    print('explore',r.status_code,r.text[:600])
except Exception as e: print('still down',e)
