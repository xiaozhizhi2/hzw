import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
nodes={
 'ref_sharedCPE':'c895db98-90bd-4610-90ce-16aa558be192',
 'my_cpe01':'3aecda28-5610-4aee-83cf-a0c31215e24d',
 'ref_cbgw15':'e72a7a24-9a91-426d-a9fa-c31fb332fa6d',
 'my_cpegw':'394cd95a-3ab3-46be-8e93-dd136915b53a',
}
cands=['config/nodes/{}/enet-smartpaths/applications','config/nodes/{}/enet-smartpaths/apps']
for name,nid in nodes.items():
    for c in cands:
        u=f'{MGR}/{c.format(nid)}'
        r=requests.get(u,headers=H,timeout=20)
        if r.status_code==200:
            d=r.json()
            rows=d.get('rows',d)
            print(name,c.split('/')[-1],'count=',len(rows) if isinstance(rows,list) else rows)
            break
    else:
        # options as fallback
        r=requests.get(f'{MGR}/config/nodes/{nid}/enet-smartpaths/options',headers=H,timeout=20)
        print(name,'options',r.status_code, r.text[:150])
