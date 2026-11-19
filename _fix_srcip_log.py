# -*- coding: utf-8
import io
P=r'D:/cbc/enet-v2-internal-supporting-tools/automate_test/tests/api/test_sharedbox.py'
s=io.open(P,encoding='utf-8').read()
a='        assert body["data"]["cpeList"][0]["srcIpList"][0]["code"] == 131136\n'
b=a+'        log("源地址格式错误，子码 131136", "PASS")\n'
assert a in s and s.count(a)==1
io.open(P,'w',encoding='utf-8').write(s.replace(a,b,1))
print('fixed')
