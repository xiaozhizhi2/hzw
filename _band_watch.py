# -*- coding: utf-8
import sys, time
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
for i in range(8):
    print('t+%ds'%(i*5),cl.db_status('ATbr_band'))
    time.sleep(5)
