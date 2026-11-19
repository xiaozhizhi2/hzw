import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT device_sn,task_state,config,additional_info FROM mgr_dm_device WHERE id='90746bde-f9ad-43b7-9b17-a1880beee3cc'")
r=cur.fetchone()
print('sn=',r[0]); print('task_state=',r[1]); print('config=',(r[2] or '')[:500]); print('addl=',(r[3] or '')[:300])
c.close()
