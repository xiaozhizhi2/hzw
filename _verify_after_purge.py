# -*- coding: utf-8
import pymysql, requests, uuid, base64, time
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",
                  database="enet_mgr",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
for node in ('eccb19cd-9fba-4b2d-a98d-6905ee375a11','394cd95a-3ab3-46be-8e93-dd136915b53a'):
    cur.execute("SELECT biz_type,name FROM mgr_cm_node_biz_object WHERE node_id=%s AND is_deleted=0 AND biz_type IN ('Route','QOSShaper')",(node,))
    print(node,'mgr残留:',cur.fetchall())
c.close()
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
for node in ('eccb19cd-9fba-4b2d-a98d-6905ee375a11','394cd95a-3ab3-46be-8e93-dd136915b53a'):
    n=requests.get(f'http://172.17.9.192:9205/enetxus/mgr/v2/nodes/{node}',headers=H,timeout=20).json()
    print(node,'syncState=',n.get('syncState'))
# 设备侧 cpegw 基线 + 两设备 qos 引用
ANCHOR='http://172.17.9.194:3000'
def sh(sn,cmd,timeout=90):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,"commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{sn}/shell/command',json=body,timeout=timeout)
    j=r.json(); return j['data'].get('commandStdout',j) if 'data' in j else j
for sn in ('0S89BZCJ3BYP0','0S6N8W23YXJ5N'):
    print('===',sn)
    print(sh(sn,"grep -c 'route ' /config/config.boot; grep -n 'interface eth' /config/config.boot | grep 30"))
