import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
for nm,node,iid in [('ref','e72a7a24-9a91-426d-a9fa-c31fb332fa6d','93691114-5987-4e1e-86cb-5a4b650419b1'),
                    ('my','394cd95a-3ab3-46be-8e93-dd136915b53a','7ad2e240-4c58-4112-b357-452caec339ce')]:
    cur.execute("SELECT eav_cfg_json FROM mgr_cm_node_biz_object WHERE id=%s",(iid,))
    print('===',nm); print(json.dumps(json.loads(cur.fetchone()[0]),ensure_ascii=False,indent=1))
c.close()
