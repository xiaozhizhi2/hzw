import sys, json
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api import mgr
# 尝试读取远端 A-end 节点（在 org 11380f8a）
remote='acbafbd4-2d0e-44d2-9d36-4f29a0527e7e'
try:
    r=mgr.describeNode('',remote,[200])
    print('可读:',r.get('name'),r.get('organizationId'))
except Exception as e:
    print('不可读:',str(e)[:200])
# automate_test 内现有节点
try:
    rows=mgr.listNode('',[200]).get('rows',[])
    print('本org节点:',[(x['name'],x['id']) for x in rows])
except Exception as e:
    print('list err',str(e)[:120])
