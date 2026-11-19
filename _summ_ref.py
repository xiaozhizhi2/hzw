import json
d=json.load(open(r'D:\cbc\hzw\_ref_cbgw15.json',encoding='utf-8'))

print('=== Ethernet interfaces ===')
for x in d['listInterfaceEthernet']['rows']:
    print(x.get('name'), '| biz',x.get('bizType'),'| wl',x.get('wlType'),
          '| vrf',(x.get('vrf') or {}).get('name'),
          '| ips',[ip.get('ipv4') for ip in x.get('ipAddresses',[])],
          '| tun',(x.get('tunnelInfo') or {}).get('name') if x.get('tunnelInfo') else None)

print('\n=== VRF ===')
for x in d['listVrf']['rows']:
    print(x.get('name'), x.get('id'), '| keys', list(x.keys()))

print('\n=== Routes ===')
for x in d['listNodeRoutes']['rows']:
    print(x.get('type'),'vrf',(x.get('vrf') or {}).get('name'),'routes',json.dumps(x.get('routes'),ensure_ascii=False)[:200])

print('\n=== Node firewalls ===')
for x in d['listNodeFirewalls']['rows']:
    print(x.get('name'),'rules',len(x.get('rules',[])),'recommend',x.get('recommendTypeList'))

print('\n=== Interface firewalls ===')
for x in d['listNodeInterfaceFirewalls']['rows']:
    print(x.get('name'),'fw',x.get('firewall',{}).get('name'),
          'binds',[(b['interfaceObject']['name'],b['direction']) for b in x.get('interfaceBindings',[])])

print('\n=== Track ===')
for x in d['listNodeTrack']['rows']:
    print(x.get('name'), json.dumps(x,ensure_ascii=False)[:250])

print('\n=== IPSec VPN ===')
for x in d['listIPSecVPN']['rows']:
    print(x.get('name'), '| keys', list(x.keys()))
