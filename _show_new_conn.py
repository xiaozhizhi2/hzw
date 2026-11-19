import sys, json
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api import mgr
GW='394cd95a-3ab3-46be-8e93-dd136915b53a'
c=mgr.listConnection('',GW,[200])['rows'][0]
print(json.dumps(c,ensure_ascii=False,indent=1))
