import sys, json
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api import mgr
NEW='394cd95a-3ab3-46be-8e93-dd136915b53a'

# 1) 删除默认接口绑定（WanFWLocalStateV2 on eth0）
binds=mgr.listNodeInterfaceFirewalls('',NEW,[200])['rows']
for b in binds:
    if b['firewall']['name']=='WanFWLocalStateV2':
        print('delete binding',b['id'])
        mgr.deleteNodeInterfaceFirewall('',NEW,b['id'],[200,204])

# 2) 删除两个默认防火墙
fws=mgr.listNodeFirewalls('',NEW,[200])['rows']
for f in fws:
    if f['name'] in ('SSH_Sec_Policy','WanFWLocalStateV2'):
        print('delete firewall',f['name'],f['id'])
        mgr.deleteNodeFirewall('',NEW,f['id'],[200,204])

print('--- after ---')
for x in mgr.listNodeFirewalls('',NEW,[200])['rows']:
    print('fw',x['name'],len(x['rules']))
for x in mgr.listNodeInterfaceFirewalls('',NEW,[200])['rows']:
    print('bind',x['name'])
