# -*- coding: utf-8
import sys, time
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
for j in range(3):
    rid='AT3del%d'%j
    cl.delete([{"RequestID":rid,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":str(9500+j)}])
    t0=time.time(); print(rid,cl.wait_terminal(rid,timeout=240)['processID'],'%.0fs'%(time.time()-t0))
