# -*- coding: utf-8
import sys
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
rid='ATdel90ee'
cl.delete([{"RequestID":rid,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":"90ee"}])
try: print('->',cl.wait_terminal(rid,timeout=150)['processID'])
except Exception as e: print('wait',e)
