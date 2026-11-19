# -*- coding: utf-8
import sys
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
ids=['AT33346a2fb','ATe0b14ab77','ATeea9b251b','202512220930112','AT35ee046fe']
err,ret=cl.parse_envelope(cl.result_query(ids))
for x in ret:
    print(x['RequestID'],'processID=',x['processID'],'resCode=',x.get('resCode'))
