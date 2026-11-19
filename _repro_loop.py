# -*- coding: utf-8
import sys, time, json, requests
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
MH={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
CPE='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
OUT='D:/cbc/hzw/_repro_results.jsonl'
ROUNDS=5
def shaper_rate(vpn_vlan):
    try:
        r=requests.get(f'http://172.17.9.192:9205/enetxus/mgr/v2/config/nodes/{CPE}/qos/shaper-policies',headers=MH,timeout=30)
        for s in r.json()['rows']:
            if str(vpn_vlan) in s['name']: return s['rateValue']
    except Exception as e: return f'err {e}'
    return None
def wait_sync():
    for _ in range(40):
        ss=requests.get(f'http://172.17.9.192:9205/enetxus/mgr/v2/nodes/{CPE}',headers=MH,timeout=20).json()['syncState']
        if ss=='Synchronized': return True
        time.sleep(5)
    return False
with open(OUT,'w',encoding='utf-8') as f:
    for i in range(1,ROUNDS+1):
        vlan=3090+i; vpn='99%02d'%i
        res={'round':i,'vpn':vpn,'vlan':vlan}
        try:
            ra='ATrp%d_add'%i
            box={"RequestID":ra,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":vpn,"gwDevID":"172.17.12.26",
             "portName":"eth0","vlanId":vlan,"localIp":"10.250.%d.1/30"%i,"peerIp":"10.250.%d.2/30"%i,
             "vxlanSrcIp":"100.149.10.19","vxlanDstIp":"100.94.10.218","lanRouteList":["10.251.%d.0/24"%i],"vpnBandWidth":100}
            cl.add([box]); cl.wait_terminal(ra,timeout=200); wait_sync()
            res['add']='ok'
            rb='ATrp%d_band'%i
            cl.update_band([{"RequestID":rb,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":vpn,"vpnBandWidth":300}])
            t0=time.time(); final=None
            while time.time()-t0<150:
                st=cl.db_status(rb)
                if st in (1,3): final=st; break
                time.sleep(5)
            res['band_status']=final if final is not None else 'TIMEOUT(150s)'
            res['band_elapsed']=round(time.time()-t0,1)
            res['actual_rate']=shaper_rate(vlan)
            res['desc']=cl.query_one(rb).get('resmsg')
        except Exception as e:
            res['error']=repr(e)
        finally:
            try:
                rd='ATrp%d_del'%i
                cl.delete([{"RequestID":rd,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":vpn}])
                try: cl.wait_terminal(rd,timeout=150)
                except Exception: pass
            except Exception as e: res['del_err']=repr(e)
        f.write(json.dumps(res,ensure_ascii=False)+'\n'); f.flush()
        print(json.dumps(res,ensure_ascii=False))
print('DONE')
