import sys, json
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
import requests
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
c = SharedBoxClient(timeout=20)

def show(tag, resp):
    print('====', tag, 'HTTP', resp.status_code)
    print(resp.text[:500])

# 1) RequestID too long (16 chars)
box_long = {'RequestID':'1234567890123456','boxSerNum':'0S6N8W23YXJ5N','custVPNID':'9100',
            'gwDevID':'10.99.99.99','portName':'eth1','vlanId':3100,
            'localIp':'10.210.254.9/30','peerIp':'10.210.254.10/30',
            'vxlanSrcIp':'100.149.10.19','vxlanDstIp':'100.94.10.218',
            'lanRouteList':['10.210.10.0/24'],'vpnBandWidth':100}
show('long RequestID', c.add([box_long]))

# 2) empty BOXResList
show('empty BOXResList', c.add([]))

# 3) resultquery unknown id
show('query unknown', c.result_query(['NO_SUCH_ID_9999']))

# 4) synservice PATCH invalid serial
sync_body={'cpeList':[{'cpeSerNum':'R14','vpnId':'2024',
    'pcList':[{'pcIp':'192.168.2.10','status':'online','change':True}]}]}
show('synservice PATCH bad serial', c.syn_service(sync_body, full=False))
