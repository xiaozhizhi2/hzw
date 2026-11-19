import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*','Content-Type':'application/json'}
GW='394cd95a-3ab3-46be-8e93-dd136915b53a'
body={"name":"eth1","fullName":"eth1.3200","vlan":3200,"description":"CU1099 eth1.3200",
 "wlType":"WAN","vrf":{"id":None,"name":"default"},
 "ipAddresses":[{"ipFamily":"IPv4","ipv4":"10.220.0.2/30"}],
 "rate":{"in":0,"out":100,"direction":"Out"},"mtu":1500,"ipFamily":"IPv4","isConfigured":True}
r=requests.post(f'{MGR}/config/nodes/{GW}/interfaces/ethernets',headers=H,json=[body],timeout=30)
print('create',r.status_code,r.text[:500])
# cleanup
if r.status_code in (200,201):
    resp=r.json()
    item=resp[0] if isinstance(resp,list) else resp
    nid=item.get('id')
    if nid:
        d=requests.delete(f'{MGR}/config/nodes/{GW}/interfaces/ethernets/{nid}',headers=H,timeout=30)
        print('cleanup',d.status_code)
