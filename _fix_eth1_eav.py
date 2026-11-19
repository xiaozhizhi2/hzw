import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
iid='7ad2e240-4c58-4112-b357-452caec339ce'
cur.execute("SELECT eav_cfg_json FROM mgr_cm_node_biz_object WHERE id=%s",(iid,))
eav=json.loads(cur.fetchone()[0])
keep={'name':eav['name']}
cur.execute("UPDATE mgr_cm_node_biz_object SET eav_cfg_json=%s WHERE id=%s",(json.dumps(keep,ensure_ascii=False),iid))
c.commit(); print('eav aligned ->',json.dumps(keep))
c.close()
