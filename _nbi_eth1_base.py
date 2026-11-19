import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
node='394cd95a-3ab3-46be-8e93-dd136915b53a'
cur.execute("""SELECT id,cfg_path,attr_name,value FROM mgr_cm_node_nbi_cfg_value
 WHERE node_id=%s AND cfg_path LIKE '%%/interfaces/ethernet/eth1%%' AND cfg_path NOT LIKE '%%vif%%'""",(node,))
rows=cur.fetchall()
for r in rows: print(r)
print('count',len(rows))
c.close()
