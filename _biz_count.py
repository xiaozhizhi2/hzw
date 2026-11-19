import pymysql, json, re
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
def load(node):
    cur.execute("SELECT biz_type,cfg_json FROM mgr_cm_node_biz_object WHERE node_id=%s AND is_deleted=0",(node,))
    return cur.fetchall()
ref=load('e72a7a24-9a91-426d-a9fa-c31fb332fa6d'); my=load('394cd95a-3ab3-46be-8e93-dd136915b53a')
# count per type
from collections import Counter
cr=Counter(r[0] for r in ref); cm=Counter(r[0] for r in my)
allt=set(cr)|set(cm)
for t in sorted(allt):
    if cr[t]!=cm[t]: print('COUNT DIFF',t,'ref',cr[t],'my',cm[t])
c.close()
