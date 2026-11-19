import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
ids=['56c74eab-f68f-4de7-9ed7-5c957b9940d4','5fc60b7b-fd88-4d72-ba01-aabb4bbf48fc','a0978d09-5212-4809-ae21-c6c77be7af3e','eb1d66f4-ee50-4ad5-9004-94419ccf5412']
ph=','.join(['%s']*len(ids))
for t in ['mgr_cm_node_nbi_cfg_value_elem','mgr_cm_node_nbi_cfg_value_object','mgr_cm_node_nbi_cfg_value']:
    cur.execute(f"DELETE FROM {t} WHERE "+('value_id' if t!='mgr_cm_node_nbi_cfg_value' else 'id')+f" IN ({ph})",ids)
    print(t,'deleted',cur.rowcount)
c.commit()
# verify remaining base eth1
cur.execute("SELECT cfg_path,attr_name FROM mgr_cm_node_nbi_cfg_value WHERE node_id='394cd95a-3ab3-46be-8e93-dd136915b53a' AND cfg_path LIKE '%%/interfaces/ethernet/eth1%%' AND cfg_path NOT LIKE '%%vif%%'")
print('remaining',cur.fetchall())
c.close()
