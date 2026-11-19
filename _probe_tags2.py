import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
r=requests.get(f'{MGR}/nodes/tags',headers=H,timeout=30)
rows=r.json()['rows']
want={'e72a7a24-9a91-426d-a9fa-c31fb332fa6d':'ref_cbgw15','394cd95a-3ab3-46be-8e93-dd136915b53a':'my_cpegw',
      'c895db98-90bd-4610-90ce-16aa558be192':'ref_sharedCPE','3aecda28-5610-4aee-83cf-a0c31215e24d':'my_cpe01'}
for x in rows:
    if x.get('nodeId') in want:
        print(want[x['nodeId']],x.get('key'),'=',x.get('value'))
