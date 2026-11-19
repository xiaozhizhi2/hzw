import sys
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
c = SharedBoxClient(timeout=20)
bad={'cpeList':[{'cpeSerNum':'0S6N8W23YXJ5N','srcIpList':[{'srcIp':'not_an_ip'}]}]}
print(c.syn_plan(bad, full=False).text[:500])
