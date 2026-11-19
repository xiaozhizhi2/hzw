import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
# distinct gwDevID from historical request params
cur.execute("SELECT request_param FROM cu_request_log WHERE request_param LIKE '%gwDevID%'")
seen={}
for (rp,) in cur.fetchall():
    try:
        d=json.loads(rp)
        for it in d['Request']['BusiParams'].get('BOXResList',[]):
            seen.setdefault(it.get('gwDevID'),set()).add(it.get('boxSerNum'))
    except Exception as e: pass
for k,v in seen.items(): print('gwDevID=',k,'boxes=',v)
# correlation table
cur.execute("SHOW TABLES")
print('tables:',[r[0] for r in cur.fetchall()])
c.close()
