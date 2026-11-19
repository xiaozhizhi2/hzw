import sys, json
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api import mgr

NEW='394cd95a-3ab3-46be-8e93-dd136915b53a'
ref=json.load(open(r'D:\cbc\hzw\_ref_cbgw15.json',encoding='utf-8'))

# VRF 映射
vrfs=mgr.listVrf('',NEW,[200]).get('rows',[])
vmap={x['name']:x['id'] for x in vrfs}
print('vmap',vmap)

def map_vrf(v):
    if not v or not v.get('name') or v['name']=='default':
        return {'name':'default','id':None}
    return {'name':v['name'],'id':vmap[v['name']]}

def clean_ip(ips):
    out=[]
    for ip in ips:
        out.append({
          'ipFamily':ip.get('ipFamily'),'servingPublicAddress':ip.get('servingPublicAddress'),
          'ipv4':ip.get('ipv4'),'ipv4External':None,'ipv6':ip.get('ipv6'),
          'ipv6External':None,'defaultRouteV4':None,'defaultRouteV6':None,
        })
    return out

# 1) 更新现有 eth0
cur=mgr.listInterfaceEthernet('',NEW,[200]).get('rows',[])
eth0=next(x for x in cur if x['fullName']=='eth0')
ref_eth0=next(x for x in ref['listInterfaceEthernet']['rows'] if x['fullName']=='eth0')
body={
  'name':'eth0','fullName':'eth0','vlan':None,'bizType':'InterfaceEthernet',
  'wlType':ref_eth0['wlType'],'description':None,'mtu':1500,'ipFamily':'IPv4',
  'rate':{'in':0,'out':0,'direction':None},'tcpMss':None,'circuitId':None,
  'vrf':{'name':'default','id':None},'firewall':None,'isConfigured':True,
  'ipAddresses':[{'ipFamily':None,'servingPublicAddress':None,'ipv4':'172.17.12.26/24',
                  'ipv4External':None,'ipv6':None,'ipv6External':None,
                  'defaultRouteV4':None,'defaultRouteV6':None}],
}
mgr.updateInterfaceEthernet('',NEW,eth0['id'],[200],request_body=body)
print('eth0 updated')

# 2) 创建 5 个 VLAN 子接口
subs=[x for x in ref['listInterfaceEthernet']['rows'] if x.get('vlan')]
bodies=[]
for x in subs:
    bodies.append({
      'name':x['name'],'fullName':x['fullName'],'vlan':x['vlan'],'bizType':'InterfaceEthernet',
      'wlType':x['wlType'],'description':x.get('description'),'mtu':x.get('mtu'),'ipFamily':'IPv4',
      'rate':x.get('rate'),'tcpMss':x.get('tcpMss'),'circuitId':x.get('circuitId'),
      'vrf':map_vrf(x.get('vrf')),'firewall':None,'isConfigured':True,
      'ipAddresses':clean_ip(x.get('ipAddresses',[])),
    })
print('creating subs',[b['fullName'] for b in bodies])
resp=mgr.createInterfaceEthernet('',NEW,[201],request_body=bodies)
print('resp',resp)
got=mgr.listInterfaceEthernet('',NEW,[200]).get('rows',[])
for x in sorted(got,key=lambda r:r['fullName']):
    print(' ',x['fullName'],x['wlType'],(x.get('vrf') or {}).get('name'),[ip.get('ipv4') for ip in x.get('ipAddresses',[])])
