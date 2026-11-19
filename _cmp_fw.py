import sys, json
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api import mgr

NEW = '3aecda28-5610-4aee-83cf-a0c31215e24d'
res = {}
for name in ['listInterfaceEthernet','listNodeFirewalls','listNodeInterfaceFirewalls','listSystemBasic']:
    res[name] = getattr(mgr, name)('', NEW, [200])
with open(r'D:\cbc\hzw\_new_sharedcpe01_detail.json','w',encoding='utf-8') as f:
    json.dump(res, f, ensure_ascii=False, indent=1)

# 对比防火墙规则数
ref = json.load(open(r'D:\cbc\hzw\_ref_sharedCPE.json',encoding='utf-8'))
for key in ['listNodeFirewalls']:
    refrows = {r['name']: r for r in ref[key]['rows']}
    newrows = {r['name']: r for r in res[key]['rows']}
    for nm in refrows:
        rr = refrows[nm]['rules']; nr = newrows.get(nm,{}).get('rules',[])
        print(nm, 'ref rules', len(rr), 'new rules', len(nr))
        # 逐条对比（忽略 ruleId）
        diffs=0
        for i,(a,b) in enumerate(zip(rr,nr)):
            ka={k:v for k,v in a.items() if k!='ruleId'}
            kb={k:v for k,v in b.items() if k!='ruleId'}
            if ka!=kb:
                diffs+=1
                if diffs<=3: print('  rule',i,'DIFF', json.dumps(ka,ensure_ascii=False)[:120], '||', json.dumps(kb,ensure_ascii=False)[:120])
        print('  total diffs:', diffs)
# 接口防火墙绑定对比
for key in ['listNodeInterfaceFirewalls']:
    print(key)
    print('  ref:', json.dumps(ref[key]['rows'],ensure_ascii=False)[:300])
    print('  new:', json.dumps(res[key]['rows'],ensure_ascii=False)[:300])
