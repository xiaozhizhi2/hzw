import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
for t in ['mgr_cm_node_nbi_cfg_value','mgr_cm_node_nbi_cfg_value_elem','mgr_cm_node_nbi_cfg_value_object']:
    cur.execute("SHOW COLUMNS FROM "+t); print('===',t); print([r[0] for r in cur.fetchall()])
c.close()
