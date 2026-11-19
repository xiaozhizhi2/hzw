# -*- coding: utf-8
import sys, time
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
rid='AT066a6b612'
print('before db=',cl.db_status(rid))
for i in range(6):
    item=cl.query_one(rid)
    print('call#%d api.processID=%s -> db=%s'%(i+1,item['processID'],cl.db_status(rid)))
    if cl.db_status(rid) in (1,3): break
    time.sleep(3)
