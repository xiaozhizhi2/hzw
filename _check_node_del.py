import pymysql
conn=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr')
cur=conn.cursor()
cur.execute("SHOW COLUMNS FROM mgr_cm_node")
cols=[c[0] for c in cur.fetchall()]
print("cols:",[c for c in cols if 'delet' in c.lower() or c in ('id','name')])
cur.execute("SELECT id, name, is_deleted FROM mgr_cm_node WHERE id IN ('3aecda28-5610-4aee-83cf-a0c31215e24d','394cd95a-3ab3-46be-8e93-dd136915b53a')")
for r in cur.fetchall(): print(r)
