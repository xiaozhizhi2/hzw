import pymysql, json
c=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT name,biz_type,cfg_json FROM mgr_cm_node_biz_object WHERE node_id=%s AND is_deleted=0",('eccb19cd-9fba-4b2d-a98d-6905ee375a11',))
for r in cur.fetchall():
    blob=r['cfg_json'] or ''
    if any(k in blob for k in ['CUSDWN','subscriber','outbound','nexthop','sourceSubnet','pathRule','PathRule','nac','NAC']):
        print('###',r['biz_type'],r['name'])
        print(blob[:3000]); print()
print('=== distinct biz_types ===')
cur.execute("SELECT DISTINCT biz_type FROM mgr_cm_node_biz_object WHERE node_id=%s AND is_deleted=0",('eccb19cd-9fba-4b2d-a98d-6905ee375a11',))
print(sorted(x['biz_type'] for x in cur.fetchall()))
