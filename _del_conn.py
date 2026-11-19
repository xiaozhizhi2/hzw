import sys
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api import mgr
GW='394cd95a-3ab3-46be-8e93-dd136915b53a'
CPE='3aecda28-5610-4aee-83cf-a0c31215e24d'
CONN='10190189-372b-46e0-9782-05464bbe0a07'
mgr.deleteConnection('',GW,CONN,[200,204])
print('deleted')
for tag,nid in [('GW',GW),('CPE',CPE)]:
    rows=mgr.listConnection('',nid,[200]).get('rows',[])
    print(tag,'connections',len(rows),[x['name'] for x in rows])
