import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
for nm,node,eth1 in [('ref','e72a7a24-9a91-426d-a9fa-c31fb332fa6d','93691114-5987-4e1e-86cb-5a4b650419b1'),
                     ('my','394cd95a-3ab3-46be-8e93-dd136915b53a','7ad2e240-4c58-4112-b357-452caec339ce')]:
    cur.execute("SELECT biz_type,cfg_json FROM mgr_cm_node_biz_object WHERE node_id=%s AND is_deleted=0",(node,))
    print('===',nm,'objects referencing eth1 id',eth1)
    for bt,cfg in cur.fetchall():
        if eth1 in cfg:
            print(' ',bt,cfg[:200])
c.close()
