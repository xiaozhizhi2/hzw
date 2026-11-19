import sys
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
import json
from lib.api import mgr

NODE = 'e72a7a24-9a91-426d-a9fa-c31fb332fa6d'
out = {}
out['node'] = mgr.describeNode('', NODE, [200])
# 列出各子资源，尝试常见 list 函数
import lib.api.mgr as M
fns = [n for n in dir(M) if n.lower().startswith('list')]
print('LIST FUNCS:', [f for f in fns])
