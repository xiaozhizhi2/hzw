import sys, json
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api import mgr

nodes = mgr.listNode('', [200], 'pageSize=50')
for r in nodes.get('rows', []):
    print(r.get('name'), r.get('id'), r.get('organizationId'), r.get('bindState'), r.get('syncState'))
