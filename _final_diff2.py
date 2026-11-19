import sys, json, copy
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api import mgr

REF='c895db98-90bd-4610-90ce-16aa558be192'
NEW='3aecda28-5610-4aee-83cf-a0c31215e24d'
calls=['listSystemBasic','listInterfaceEthernet','listConnection','listConnectionProtocol',
       'listNodeRoutes','listNodeV6Routes','listNat','listNodeFirewalls','listNodeInterfaceFirewalls',
       'listNodeOspf','listNodeBgp','listNodeTrack','listNodeMultiTrack','listNodeDpi','listVrf',
       'listIPSecVPN','listNodeTags']

AUDIT={'id','nodeId','organizationId','createdTime','updatedTime','createdBy','updatedBy','additionalInfo'}
def clean(o):
    if isinstance(o,dict):
        return {k:clean(v) for k,v in o.items() if k not in AUDIT}
    if isinstance(o,list):
        return [clean(x) for x in o]
    return o

def dump(nid):
    o={}
    for c in calls:
        try: o[c]=getattr(mgr,c)('',nid,[200]).get('rows',[])
        except Exception as e: o[c]=[]
    return o
r=dump(REF); n=dump(NEW)
allok=True
for c in calls:
    rr=[clean(x) for x in r[c]]; nn=[clean(x) for x in n[c]]
    # 名称可能为 None（路由/标签），用整体结构对比
    def nm(x): return x.get('name') or x.get('key') or json.dumps(x,sort_keys=True,ensure_ascii=False)
    rmap={nm(x):x for x in rr}; nmap={nm(x):x for x in nn}
    if set(rmap)!=set(nmap):
        print(c,'NAME MISMATCH',set(rmap),set(nmap)); allok=False; continue
    for k in rmap:
        a=rmap[k]; b=nmap[k]
        # eth0 允许 IP 差异
        if c=='listInterfaceEthernet' and k=='eth0':
            ia=a.get('ipAddresses'); ib=b.get('ipAddresses')
            a2=copy.deepcopy(a); b2=copy.deepcopy(b)
            a2['ipAddresses']=[{kk:vv for kk,vv in ip.items() if kk!='ipv4'} for ip in a2.get('ipAddresses',[])]
            b2['ipAddresses']=[{kk:vv for kk,vv in ip.items() if kk!='ipv4'} for ip in b2.get('ipAddresses',[])]
            if a2==b2:
                print(c,k,'OK (IP',[x.get('ipv4') for x in ia],'->',[x.get('ipv4') for x in ib],')'); continue
            print(c,k,'DIFF'); allok=False; continue
        if a==b: print(c,k,'OK')
        else:
            print(c,k,'DIFF'); print('  ref',json.dumps(a,ensure_ascii=False)[:200]); print('  new',json.dumps(b,ensure_ascii=False)[:200]); allok=False
print('\n=== ALL ALIGNED ===' if allok else '\n=== HAS DIFF ===')
