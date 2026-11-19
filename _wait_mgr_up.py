# -*- coding: utf-8
import requests, time
url='http://172.17.9.192:9205/enetxus/mgr/v2/nodes/eccb19cd-9fba-4b2d-a98d-6905ee375a11'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
for _ in range(40):
    try:
        r=requests.get(url,headers=H,timeout=15)
        if r.status_code==200:
            print('mgr UP'); break
    except Exception as e:
        print('down',type(e).__name__)
    time.sleep(10)
