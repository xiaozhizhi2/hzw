import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
for nm,nid in [('ref_cbgw15','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my_cpegw','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    cur.execute("SELECT name,biz_type,cfg_json FROM mgr_cm_node_biz_object WHERE node_id=%s AND is_deleted=0 AND (name='eth1' OR name LIKE 'eth1')",(nid,))
    for r in cur.fetchall():
        print('===',nm,r[0],r[1])
        print(r[2][:600])
c.close()
