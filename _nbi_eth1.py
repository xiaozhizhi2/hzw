import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
for nm,node in [('ref','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    cur.execute("SELECT cfg_path,attr_name,value FROM mgr_cm_node_nbi_cfg_value WHERE node_id=%s AND cfg_path LIKE '%%eth1%%' AND cfg_path NOT LIKE '%%vif%%'",(node,))
    print('===',nm)
    for r in cur.fetchall(): print(' ',r)
c.close()
