import sys, time, threading, requests
sys.path.insert(0,r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
GW='394cd95a-3ab3-46be-8e93-dd136915b53a'
cl=SharedBoxClient()
rid='AT'+str(int(time.time()))[-9:]
n=str(int(time.time()))[-3:]
box={"RequestID":rid,"boxSerNum":"0S6M1M1AEXJGA","custVPNID":"8"+n,"gwDevID":"172.17.12.26",
 "portName":"eth0","vlanId":3200,"localIp":"10.220.0.1/30","peerIp":"10.220.0.2/30",
 "vxlanSrcIp":"100.149.10.19","vxlanDstIp":"100.94.10.218",
 "lanRouteList":["25.5.99.0/24"],"vpnBandWidth":100}
cl.add([box])
time.sleep(1)
log=[]
stop=False
def poll():
    t0=time.time()
    while not stop:
        try:
            ie=requests.get(f'{MGR}/config/nodes/{GW}/interfaces/ethernets',headers=H,timeout=10).json()['total']
            rt=requests.get(f'{MGR}/config/nodes/{GW}/routes',headers=H,timeout=10).json()
            rc=rt.get('total') if isinstance(rt,dict) else len(rt)
            log.append((round(time.time()-t0,2),ie,rc))
        except Exception as e:
            log.append((round(time.time()-t0,2),'ERR',str(e)[:40]))
        time.sleep(0.25)
th=threading.Thread(target=poll); th.start()
jr=cl.run_job(timeout=120)
time.sleep(2)
stop=True; th.join()
print('job',jr.status_code)
prev=None
for e in log:
    if e[1:]!=prev:
        print(e); prev=e[1:]
print('total samples',len(log))
