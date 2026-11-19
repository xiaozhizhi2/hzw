# -*- coding: utf-8
import sys, time
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
rid='ATdel9601'
cl.delete([{"RequestID":rid,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":"9601"}])
t0=time.time()
while time.time()-t0<200:
    s=cl.db_status(rid); print('t+%.0fs'% (time.time()-t0),s)
    if s in (1,3): break
    time.sleep(5)
