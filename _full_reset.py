# -*- coding: utf-8
import requests, uuid, base64, time
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
ANCHOR='http://172.17.9.194:3000'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*","Content-Type":"application/json"}
nodes={'eccb19cd-9fba-4b2d-a98d-6905ee375a11':('0S89BZCJ3BYP0','eth0',set()),
       '394cd95a-3ab3-46be-8e93-dd136915b53a':('0S6N8W23YXJ5N','eth1',
            {'eth1_7','eth1_14','eth1_188','eth1_2102'})}

def anchor_sh(sn,cmd,timeout=60):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,
          "commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{sn}/shell/command',json=body,timeout=timeout)
    j=r.json()
    return j['data'].get('commandStdout',j) if 'data' in j else j

for node,(sn,base,keep_prefixes) in nodes.items():
    rows=requests.get(f'{MGR}/config/nodes/{node}/qos/shaper-policies',headers=H,timeout=20).json()['rows']
    extra=[s for s in rows if not any(s['name'].startswith(k) for k in keep_prefixes)]
    # device-side: remove qos egress references + shaper + any vif for these names
    lines=['#!/bin/bash','source /opt/vyatta/etc/functions/script-template','configure']
    vlans=set()
    for s in extra:
        nm=s['name']  # e.g. eth0_3001-Rate-out
        if '_' in nm:
            intf,rest=nm.split('_',1)
            vpart=rest.split('-')[0]
            if vpart.isdigit():
                v=int(vpart); vlans.add(v)
                lines.append(f'delete qos interface {intf}.{v}')
        lines.append(f'delete qos policy shaper {nm}')
    for v in sorted(vlans):
        lines.append(f'delete interfaces ethernet {base} vif {v}')
    lines += ['commit','save','exit','']
    b64=base64.b64encode('\n'.join(lines).encode()).decode()
    print(sn, anchor_sh(sn,f'echo {b64}|base64 -d > /tmp/reset.sh && nohup bash /tmp/reset.sh > /tmp/reset.out 2>&1 & echo started'))
print('device scripts launched; waiting...')
time.sleep(25)
for node,(sn,base,keep_prefixes) in nodes.items():
    print('=== verify',sn)
    print(anchor_sh(sn,'cat /tmp/reset.out'))
