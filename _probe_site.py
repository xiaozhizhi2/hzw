import sys, json
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api import mgr

# automate_test org id
ORG = '695d02da-e695-469d-b193-ad71e281484c'
try:
    sites = mgr.listSite('', [200], f'organizationId={ORG}')
    print('SITES:')
    for r in sites.get('rows', []):
        print(' ', r.get('name'), r.get('id'))
except Exception as e:
    print('site err', e)
# 节点模板
try:
    tpls = mgr.listNodeTemplates('', [200])
    print('TEMPLATES:')
    for r in tpls.get('rows', []):
        print(' ', r.get('name'), r.get('id'))
except Exception as e:
    print('tpl err', e)
