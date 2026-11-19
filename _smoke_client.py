import sys
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
c = SharedBoxClient(timeout=20)
r = c.result_query(['100001601110005'])
err, ret = c.parse_envelope(r)
print('HTTP', r.status_code, 'Code', err['Code'], 'Message', err['Message'])
print('RetList', ret)
