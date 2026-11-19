import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
NODE='394cd95a-3ab3-46be-8e93-dd136915b53a'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
r=requests.get(f'{MGR}/config/nodes/{NODE}/routes',headers=H,timeout=30).json()
print('routes total',r.get('total'))
# candidate qos lines
c=requests.get(f'{MGR}/config/nodes/{NODE}/candidate',headers=H,timeout=30).json()
txt=c if isinstance(c,str) else c.get('candidate') or c.get('config') or str(c)
qos=[l for l in txt.splitlines() if 'qos' in l.lower() or 'shaper' in l.lower()]
print('qos candidate lines:',len(qos))
for l in qos[:10]: print(' ',l.strip()[:90])
