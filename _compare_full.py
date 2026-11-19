# -*- coding: utf-8
import sys, json
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
err,ret=cl.parse_envelope(cl.result_query(['AT7f7d2fc65','AT33346a2fb','ATbad22f4cb']))
for x in ret:
    print(json.dumps(x,ensure_ascii=False))
