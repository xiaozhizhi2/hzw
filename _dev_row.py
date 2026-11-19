import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SHOW COLUMNS FROM mgr_dm_device"); cols=[r[0] for r in cur.fetchall()]
print('cols:',cols)
cur.execute("SELECT * FROM mgr_dm_device WHERE id='90746bde-f9ad-43b7-9b17-a1880beee3cc'")
d=dict(zip(cols,cur.fetchone()))
for k in ('id','serial_num','controller_id','state','status','is_managed','lifecycle_state','connectivity_state'):
    if k in d: print(k,'=',d[k])
c.close()
