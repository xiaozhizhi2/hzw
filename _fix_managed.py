import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("UPDATE mgr_cm_node_device SET is_managed=1 WHERE node_id='394cd95a-3ab3-46be-8e93-dd136915b53a'")
c.commit()
cur.execute("SELECT is_managed FROM mgr_cm_node_device WHERE node_id='394cd95a-3ab3-46be-8e93-dd136915b53a'")
print('now',cur.fetchone())
c.close()
