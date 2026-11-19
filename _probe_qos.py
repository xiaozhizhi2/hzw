import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT name,cfg_json FROM mgr_cm_node_biz_object WHERE node_id=%s AND biz_type='QOSShaper' AND is_deleted=0",
            ('394cd95a-3ab3-46be-8e93-dd136915b53a',))
for nm,cfg in cur.fetchall():
    print(nm,json.dumps(json.loads(cfg),ensure_ascii=False)[:150])
c.close()
