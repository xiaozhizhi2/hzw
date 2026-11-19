# -*- coding: utf-8
import sys, copy, uuid, itertools, pymysql
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
import config

SN='0S89BZCJ3BYP0'; NODE='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
c=SharedBoxClient()
_n=itertools.count(50)
def rid(): return 'AT'+uuid.uuid4().hex[:9]
def fresh_box(r):
    n=next(_n)
    return {"RequestID":r,"boxSerNum":SN,"custVPNID":"9"+r[-3:],
            "gwDevID":config.SHAREBOX_GW_DEV_ID,"portName":"eth0","vlanId":3000+n,
            "localIp":f"10.250.{n}.1/30","peerIp":f"10.250.{n}.2/30",
            "vxlanSrcIp":"100.149.10.19","vxlanDstIp":"100.94.10.218",
            "lanRouteList":[f"10.251.{n}.0/24"],"vpnBandWidth":100}

def path_policy_state(vpn):
    db=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
    cur=db.cursor(pymysql.cursors.DictCursor)
    cur.execute("SELECT name,biz_type,is_deleted FROM mgr_cm_node_biz_object WHERE node_id=%s AND biz_type IN ('eNetSmartpathPath','eNetSmartpathPolicy') AND name LIKE %s",(NODE,'%'+vpn+'%'))
    out={r['biz_type']:r['is_deleted'] for r in cur.fetchall()}
    # policy name is date-based, fetch separately
    cur.execute("SELECT name,biz_type,is_deleted FROM mgr_cm_node_biz_object WHERE node_id=%s AND biz_type='eNetSmartpathPolicy' AND is_deleted=0",(NODE,))
    pol=[r['name'] for r in cur.fetchall()]
    db.close()
    return out, pol

r1=rid(); b=fresh_box(r1); vpn=b['custVPNID']
print('vpn',vpn,'add...')
c.add([b]); print('add result',c.wait_terminal(r1,timeout=180)['processID'])
print('after add:',path_policy_state(vpn))

r2=rid(); dup=copy.deepcopy(b); dup['RequestID']=r2  # 完全相同，仅 RequestID 不同
print('exact duplicate...')
c.add([dup]); print('dup result',c.wait_terminal(r2,timeout=120)['processID'])
print('after exact dup:',path_policy_state(vpn))
