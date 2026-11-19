import requests,time,subprocess,sys
SN='0S6M1M1M1AEXJGA'; IP='172.17.12.25'
def ping():
    r=subprocess.run(['ping','-n','1','-w','2000',IP],capture_output=True)
    return r.returncode==0
def tunnel():
    try:
        d=requests.get('http://172.17.9.194:3000/management/v1/nodes/connection-info',timeout=15).json()
        c=d['data']['activeNodeConnections'].get(SN)
        return c
    except Exception as e:
        return None
start=time.time()
while time.time()-start < 600:
    c=tunnel()
    print(time.strftime('%H:%M:%S'),'ping',ping(),'tunnel', 'UP '+c.get('hostname','') if c else 'down',flush=True)
    if c:
        print('CONNECTED',c); break
    time.sleep(15)
