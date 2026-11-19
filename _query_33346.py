# -*- coding: utf-8
import sys
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
resp=cl.result_query(['AT33346a2fb'])
err,ret=cl.parse_envelope(resp)
print('err',err)
print('ret',ret)
