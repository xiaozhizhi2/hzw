import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
for nm,nid in [('ref_cbgw15','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my_cpegw','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    cur.execute("SELECT state,binding_state,site_id,biz_cfg_json FROM mgr_cm_node WHERE id=%s",(nid,))
    r=cur.fetchone()
    print('===',nm,'state',r[0],'bind',r[1],'site',r[2])
    print('biz_cfg_json',r[3][:500])
c.close()
