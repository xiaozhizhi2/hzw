import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
for nm,nid in [('ref_cbgw','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my_cpegw','394cd95a-3ab3-46be-8e93-dd136915b53a'),
               ('ref_cpe','c895db98-90bd-4610-90ce-16aa558be192'),('my_cpe01','3aecda28-5610-4aee-83cf-a0c31215e24d')]:
    cur.execute("SELECT biz_type,cfg_json FROM mgr_cm_node_biz_object WHERE node_id=%s AND is_deleted=0 AND biz_type IN ('VRFDefault','VRF')",(nid,))
    rows=cur.fetchall()
    print('===',nm,[(r[0]) for r in rows])
    for r in rows: print('  ',r[1][:100])
c.close()
