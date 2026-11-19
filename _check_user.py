# -*- coding: utf-8
import pymysql
db=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=db.cursor(pymysql.cursors.DictCursor)
cur.execute("SHOW TABLES LIKE '%user%'")
print([list(r.values())[0] for r in cur.fetchall()])
for t in ['mgr_user','mgr_system_user']:
    try:
        cur.execute(f"SELECT id,user_name,name FROM {t} WHERE id='2e546c6f-e94c-469b-84f3-ff5cc740a759'")
        print(t,cur.fetchall())
    except Exception as e:
        print(t,'err',str(e)[:80])
