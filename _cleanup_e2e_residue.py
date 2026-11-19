# -*- coding: utf-8
import requests, uuid, base64, time
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
ANCHOR='http://172.17.9.194:3000'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*","Content-Type":"application/json"}
# node -> (sn, device base iface, keep shaper prefixes, keep base interface fullNames)
NODES={
 'eccb19cd-9fba-4b2d-a98d-6905ee375a11':('0S89BZCJ3BYP0','eth0',set(),{'eth0'}),
 '394cd95a-3ab3-46be-8e93-dd136915b53a':('0S6N8W23YXJ5N','eth1',
      {'eth1_7','eth1_14','eth1_188','eth1_2102'},{'eth0','eth1'}),
}
def get(p):
    d=requests.get(f'{MGR}/{p}',headers=H,timeout=30).json()
    return d.get('rows',d)
def anchor_sh(sn,cmd,timeout=90):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,
          "commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{sn}/shell/command',json=body,timeout=timeout)
    j=r.json()
    return j['data'].get('commandStdout',j) if 'data' in j else j

for node,(sn,base,keep_sh,keep_eth) in NODES.items():
    print(f'===== mgr cleanup {node} ({sn}) =====')
    # 1) bindings
    for b in get(f'config/nodes/{node}/qos/shaper-policies/bindings'):
        print(' binding del',b.get('name'),requests.delete(
            f"{MGR}/config/nodes/{node}/qos/shaper-policies/bindings/{b['id']}",headers=H,timeout=60).status_code)
    # 2) shapers (keep baseline prefixes)
    for s in get(f'config/nodes/{node}/qos/shaper-policies'):
        if not any(s['name'].startswith(k) for k in keep_sh):
            print(' shaper del',s['name'],requests.delete(
                f"{MGR}/config/nodes/{node}/qos/shaper-policies/{s['id']}",headers=H,timeout=60).status_code)
    # 3) NAC policies (all test-created)
    for p in get(f'config/nodes/{node}/enet-smartpaths/policies'):
        print(' policy del',p['name'],requests.delete(
            f"{MGR}/config/nodes/{node}/enet-smartpaths/policies/{p['id']}",headers=H,timeout=60).status_code)
    # 4) smartpaths (test VPN paths)
    for p in get(f'config/nodes/{node}/enet-smartpaths/paths'):
        print(' path del',p['name'],requests.delete(
            f"{MGR}/config/nodes/{node}/enet-smartpaths/paths/{p['id']}",headers=H,timeout=60).status_code)
    # 5) sub-interfaces (keep base interfaces)
    for e in get(f'config/nodes/{node}/interfaces/ethernets'):
        if e.get('fullName') not in keep_eth:
            print(' eth del',e.get('fullName'),requests.delete(
                f"{MGR}/config/nodes/{node}/interfaces/ethernets/{e['id']}",headers=H,timeout=60).status_code)

# device-side cleanup (dynamic vlans from remaining non-baseline shapers already removed;
# sweep any vif/qos left on device)
for node,(sn,base,keep_sh,keep_eth) in NODES.items():
    rows=get(f'config/nodes/{node}/qos/shaper-policies')
    extra=[s for s in rows if not any(s['name'].startswith(k) for k in keep_sh)]
    lines=['#!/bin/bash','source /opt/vyatta/etc/functions/script-template','configure']
    vlans=set()
    for s in extra:
        nm=s['name']
        if '_' in nm:
            intf,rest=nm.split('_',1); vpart=rest.split('-')[0]
            if vpart.isdigit():
                v=int(vpart); vlans.add(v); lines.append(f'delete qos interface {intf}.{v}')
        lines.append(f'delete qos policy shaper {nm}')
    # sweep common test vif range on device to be safe
    for v in range(3001,3020):
        lines.append(f'delete qos interface {base}.{v}')
        lines.append(f'delete interfaces ethernet {base} vif {v}')
    lines += ['commit','save','exit','']
    b64=base64.b64encode('\n'.join(lines).encode()).decode()
    print(sn, anchor_sh(sn,f'echo {b64}|base64 -d > /tmp/r.sh && nohup bash /tmp/r.sh > /tmp/r.out 2>&1 & echo started'))
print('device scripts launched; waiting...')
time.sleep(30)
for node,(sn,base,keep_sh,keep_eth) in NODES.items():
    print('=== verify',sn); print(anchor_sh(sn,'cat /tmp/r.out'))
