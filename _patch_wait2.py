# -*- coding: utf-8
import io
p=r'D:\cbc\enet-v2-internal-supporting-tools\automate_test\tests\api\test_sharedbox.py'
s=io.open(p,encoding='utf-8').read()
old='''        assert client.wait_terminal(rid_sub1, timeout=120)["processID"] == PROCESS_SUCCESS
        rid_sub2 = unique_rid()'''
new='''        assert client.wait_terminal(rid_sub1, timeout=120)["processID"] == PROCESS_SUCCESS
        wait_synchronized(CPE01_NODE)
        rid_sub2 = unique_rid()'''
assert old in s
s=s.replace(old,new)
io.open(p,'w',encoding='utf-8',newline='').write(s)
print('patched')
