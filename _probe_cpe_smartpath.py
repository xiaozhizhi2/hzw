import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
for nm,node in [('refCPE','c895db98-90bd-4610-90ce-16aa558be192'),('myCPE','3aecda28-5610-4aee-83cf-a0c31215e24d')]:
    cur.execute("SELECT biz_type,cfg_json FROM mgr_cm_node_biz_object WHERE node_id=%s AND is_deleted=0",(node,))
    print('===',nm)
    for r in cur.fetchall():
        if 'martpath' in r[0] or 'olicy' in r[0] or 'Rule' in r[0]:
            print(r[0],r[1][:300])
c.close()
