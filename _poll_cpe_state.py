import sys, time, threading, requests
sys.path.insert(0,r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
CPE='3aecda28-5610-4aee-83cf-a0c31215e24d'
cl=SharedBoxClient(); rid='AT'+str(int(time.time()))[-9:]
box={"peerIp":"100.201.254.6/30","vlanId":345,"gwDevID":"172.17.12.26","localIp":"100.201.254.5/30",
 "portName":"eth0","RequestID":rid,"boxSerNum":"0S6M1M1AEXJGA","custVPNID":"222",
 "lanRouteList":["100.201.5.0/24","100.201.6.0/24"],"vpnBandWidth":30}
cl.add([box]); time.sleep(1)
log=[]; stop=False
def poll():
    t0=time.time()
    while not stop:
        try:
            ie=requests.get(f'{MGR}/config/nodes/{CPE}/interfaces/ethernets',headers=H,timeout=10).json()['total']
            rt=requests.get(f'{MGR}/config/nodes/{CPE}/routes',headers=H,timeout=10).json().get('total')
            log.append((round(time.time()-t0,2),ie,rt))
        except Exception as e: log.append(('err',str(e)[:30]))
        time.sleep(0.25)
th=threading.Thread(target=poll); th.start()
cl.run_job(timeout=120); time.sleep(2); stop=True; th.join()
prev=None
for e in log:
    if e[1:]!=prev: print(e); prev=e[1:]
