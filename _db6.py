import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT request_param FROM cu_request_log WHERE request_id='100001601110005'")
rp=cur.fetchone()[0]
print('RAW PARAM TYPE:',type(rp))
print(rp[:1200])
print('--- correlation sample ---')
cur.execute("SELECT * FROM cu_id_correlation LIMIT 5")
cols=[d[0] for d in cur.description]; print(cols)
for r in cur.fetchall(): print(r)
c.close()
