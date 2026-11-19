import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
def get(iid):
    cur.execute("SELECT cfg_json FROM mgr_cm_node_biz_object WHERE id=%s",(iid,)); return json.loads(cur.fetchone()[0])
a=get('93691114-5987-4e1e-86cb-5a4b650419b1'); b=get('7ad2e240-4c58-4112-b357-452caec339ce')
for k in sorted(set(a)|set(b)):
    if a.get(k)!=b.get(k): print('DIFF',k,a.get(k),b.get(k))
print('identical:',a==b)
c.close()
