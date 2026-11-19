import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SHOW TABLES LIKE '%app%'")
print('app tables:',[r[0] for r in cur.fetchall()])
for t in ['mgr_application','mgr_app']:
    try:
        cur.execute(f"SELECT COUNT(*) FROM {t}"); print(t,'count',cur.fetchone()[0])
    except Exception as e: print(t,'err',e)
c.close()
