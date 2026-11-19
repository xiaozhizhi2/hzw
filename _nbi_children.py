import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
ids=['56c74eab-f68f-4de7-9ed7-5c957b9940d4','5fc60b7b-fd88-4d72-ba01-aabb4bbf48fc','a0978d09-5212-4809-ae21-c6c77be7af3e','eb1d66f4-ee50-4ad5-9004-94419ccf5412']
ph=','.join(['%s']*len(ids))
cur.execute(f"SELECT COUNT(*) FROM mgr_cm_node_nbi_cfg_value_elem WHERE value_id IN ({ph})",ids); print('elem rows',cur.fetchone()[0])
cur.execute(f"SELECT COUNT(*) FROM mgr_cm_node_nbi_cfg_value_object WHERE value_id IN ({ph})",ids); print('object rows',cur.fetchone()[0])
c.close()
