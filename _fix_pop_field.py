import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT biz_cfg_json FROM mgr_cm_node WHERE id='394cd95a-3ab3-46be-8e93-dd136915b53a'")
d=json.loads(cur.fetchone()[0])
print('before pop=',d.get('pop'))
d['pop']={"id":None,"name":None,"description":None}
cur.execute("UPDATE mgr_cm_node SET biz_cfg_json=%s WHERE id='394cd95a-3ab3-46be-8e93-dd136915b53a'",(json.dumps(d),))
c.commit(); print('pop set to empty object')
c.close()
