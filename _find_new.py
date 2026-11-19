import sys
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api import mgr
nodes = mgr.listNode('', [200], 'pageSize=50')
for r in nodes.get('rows', []):
    if r.get('organizationId') == '695d02da-e695-469d-b193-ad71e281484c':
        print(r.get('name'), r.get('id'), r.get('bindState'), r.get('syncState'))
