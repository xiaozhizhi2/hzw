import sys, json
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api import mgr
NEW='394cd95a-3ab3-46be-8e93-dd136915b53a'
ref=json.load(open(r'D:\cbc\hzw\_ref_cbgw15.json',encoding='utf-8'))

def norm_itf(x):
    return (x['fullName'],x.get('wlType'),(x.get('vrf') or {}).get('name'),
            tuple(sorted(ip.get('ipv4') or '' for ip in x.get('ipAddresses',[]))),
            x.get('vlan'), (x.get('rate') or {}).get('out'))

def norm_route(c):
    return (c['vrf']['name'],tuple(sorted((r['route'],r['nextHop'],r['distance']) for r in c['routes'])))

def norm_fw(x):
    return (x['name'],tuple(sorted((r['ruleId'],r['protocol'],r['action'],r['disable'],
            tuple(sorted(r.get('srcAddresses',[]))),tuple(sorted(r.get('destAddresses',[]))),
            tuple(sorted(r.get('srcPorts',[]))),tuple(sorted(r.get('destPorts',[])))) for r in x['rules'])))

new_itf=mgr.listInterfaceEthernet('',NEW,[200])['rows']
ref_itf=ref['listInterfaceEthernet']['rows']
# 参考里含连接生成的 tun 接口，排除
ri=sorted(norm_itf(x) for x in ref_itf if not x['fullName'].startswith('tun'))
ni=sorted(norm_itf(x) for x in new_itf)
print('接口一致:',ri==ni)
if ri!=ni:
    print(' ref',ri);print(' new',ni)

rr=sorted(norm_route(c) for c in ref['listNodeRoutes']['rows'])
nr=sorted(norm_route(c) for c in mgr.listNodeRoutes('',NEW,[200])['rows'])
print('路由一致:',rr==nr)
if rr!=nr: print(' ref',rr);print(' new',nr)

rf=sorted(norm_fw(x) for x in ref['listNodeFirewalls']['rows'])
nf=sorted(norm_fw(x) for x in mgr.listNodeFirewalls('',NEW,[200])['rows'])
print('防火墙一致:',rf==nf)

# 接口绑定
rb=sorted((x['firewall']['name'],tuple(sorted((b['interfaceObject']['name'],b['direction']) for b in x['interfaceBindings']))) for x in ref['listNodeInterfaceFirewalls']['rows'])
nb=sorted((x['firewall']['name'],tuple(sorted((b['interfaceObject']['name'],b['direction']) for b in x['interfaceBindings']))) for x in mgr.listNodeInterfaceFirewalls('',NEW,[200])['rows'])
print('接口绑定一致:',rb==nb)
if rb!=nb: print(' ref',rb);print(' new',nb)

# VRF
rv=sorted((x['name'],x['tableId']) for x in ref['listVrf']['rows'])
nv=sorted((x['name'],x['tableId']) for x in mgr.listVrf('',NEW,[200])['rows'])
print('VRF一致:',rv==nv)

# track（仅自包含的 102）
rt=sorted((x['trackId'],x['remoteIp'],x['gateway'],x['interval'],x['multiplier']) for x in ref['listNodeTrack']['rows'] if x['autoCreate']==False)
nt=sorted((x['trackId'],x['remoteIp'],x['gateway'],x['interval'],x['multiplier']) for x in mgr.listNodeTrack('',NEW,[200])['rows'])
print('track(102)一致:',rt==nt)
