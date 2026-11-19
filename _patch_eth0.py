# -*- coding: utf-8
import io
p=r'D:\cbc\enet-v2-internal-supporting-tools\automate_test\tests\api\test_sharedbox.py'
s=io.open(p,encoding='utf-8').read()
old='''    eth0 = next(e for e in _get_json(f"config/nodes/{node_id}/interfaces/ethernets")
                if e["name"] == "eth0")'''
new='''    eth0 = next(e for e in _get_json(f"config/nodes/{node_id}/interfaces/ethernets")
                if e.get("fullName") == "eth0" and not e.get("vlan"))'''
assert old in s
io.open(p,'w',encoding='utf-8',newline='').write(s.replace(old,new))
print('patched')
