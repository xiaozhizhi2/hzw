import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
tables=['mgr_cm_node','mgr_cm_node_biz_object','mgr_cm_node_device','mgr_cm_node_tag',
        'mgr_cm_node_nbi_cfg_value','mgr_cm_node_nbi_cfg_value_elem','mgr_cm_node_nbi_cfg_value_object',
        'mgr_dm_device','mgr_dm_device_interface']
for t in tables:
    cur.execute("SHOW COLUMNS FROM %s"%t)
    cols=[r[0] for r in cur.fetchall()]
    orgcols=[x for x in cols if 'org' in x.lower()]
    print(t,'->',orgcols)
c.close()
