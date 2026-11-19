import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
def fw(node):
    cur.execute("SELECT biz_type,name,cfg_json FROM mgr_cm_node_biz_object WHERE node_id=%s AND biz_type LIKE 'Firewall%%' AND is_deleted=0",(node,))
    return cur.fetchall()
for nm,node in [('ref','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    print('===',nm)
    for bt,nm2,cfg in fw(node): print(bt,nm2,json.dumps(json.loads(cfg),ensure_ascii=False)[:150])
c.close()
