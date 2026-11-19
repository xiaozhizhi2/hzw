import pymysql, requests
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SHOW COLUMNS FROM mgr_dm_device_controller_link"); print('cols:',[r[0] for r in cur.fetchall()])
cur.execute("SELECT * FROM mgr_dm_device_controller_link WHERE device_id='90746bde-f9ad-43b7-9b17-a1880beee3cc'")
cols=[d[0] for d in cur.description]
for r in cur.fetchall(): print(dict(zip(cols,r)))
c.close()
