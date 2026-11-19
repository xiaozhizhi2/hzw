import sys, time, requests, pymysql
sys.path.insert(0,r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
import config
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
client=SharedBoxClient(timeout=30)
CPE01_SN='0S6M1M1AEXJGA'; VPN='91a5'
rid='AT'+__import__('uuid').uuid4().hex[:9]
t=time.time(); r=client.delete([{"RequestID":rid,"boxSerNum":CPE01_SN,"custVPNID":VPN}])
err,ret=client.parse_envelope(r)
print('delete accepted',r.status_code,err['Code'],'rid=',rid,'in %.2fs'%(time.time()-t))
# 单次触发 job，之后只轮询不重复触发
t=time.time(); jr=client.run_job(timeout=120)
print('job trigger %.2fs'%(time.time()-t),jr.status_code,jr.text[:60])
for i in range(20):
    item=client.query_one(rid)
    pid=item['processID'] if item else None
    print(i,'processID=',pid,'resCode=',item.get('resCode') if item else None,'@%.1fs'%(time.time()-t))
    if pid in (1,3): break
    time.sleep(3)
