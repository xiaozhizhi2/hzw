import sys, json
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')

ref = json.load(open(r'D:\cbc\hzw\_ref_sharedCPE.json',encoding='utf-8'))
new = json.load(open(r'D:\cbc\hzw\_new_sharedcpe01_detail.json',encoding='utf-8'))

# 接口防火墙绑定语义对比
def norm_binding(rows):
    out=[]
    for r in rows:
        out.append({
          'fw': r['firewall']['name'],
          'binds': [(b['interfaceObject']['name'], b['direction']) for b in r['interfaceBindings']]
        })
    return out
print('REF binding:', norm_binding(ref['listNodeInterfaceFirewalls']['rows']))
print('NEW binding:', norm_binding(new['listNodeInterfaceFirewalls']['rows']))

# eth0 语义对比
def norm_itf(rows):
    out=[]
    for r in rows:
        out.append({
          'name': r['name'], 'wlType': r['wlType'], 'bizType': r['bizType'],
          'vrf': (r['vrf'] or {}).get('name'),
          'ips': [ip['ipv4'] for ip in r['ipAddresses']],
          'mtu': r['mtu'], 'rate': r['rate'],
        })
    return out
print('REF eth0:', json.dumps(norm_itf(ref['listInterfaceEthernet']['rows']),ensure_ascii=False))
print('NEW eth0:', json.dumps(norm_itf(new['listInterfaceEthernet']['rows']),ensure_ascii=False))
