import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT id,name,biz_type,cfg_json FROM mgr_cm_node_biz_object WHERE node_id='e72a7a24-9a91-426d-a9fa-c31fb332fa6d' AND is_deleted=0 AND biz_type='VRFDefault'")
for r in cur.fetchall(): print(r[0],r[1],r[2],r[3])
c.close()
