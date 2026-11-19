import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT * FROM mgr_cm_node_biz_object WHERE id='7f4aee0c-8311-4198-9319-f1728573552a'")
cols=[d[0] for d in cur.description]
row=cur.fetchone()
for k,v in zip(cols,row): print(k,'=',v)
c.close()
