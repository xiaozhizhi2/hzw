import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
for t in ('mgr_cm_node_nbi_cfg_value','mgr_cm_node_nbi_cfg_value_elem','mgr_cm_node_nbi_cfg_value_object'):
    try:
        cur.execute(f"SELECT COUNT(*) FROM {t} WHERE node_id=%s",('394cd95a-3ab3-46be-8e93-dd136915b53a',))
        print(t,cur.fetchone()[0])
    except Exception as e:
        print(t,'ERR',e)
cur.execute("SELECT COUNT(*) FROM mgr_cm_node_biz_object WHERE node_id=%s AND is_deleted=0 AND eav_cfg_json IS NOT NULL AND eav_cfg_json!='null'",('394cd95a-3ab3-46be-8e93-dd136915b53a',))
print('non-empty eav:',cur.fetchone()[0])
c.close()
