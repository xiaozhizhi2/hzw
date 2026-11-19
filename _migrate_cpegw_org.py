import pymysql, json
OLD_NODE='394cd95a-3ab3-46be-8e93-dd136915b53a'
OLD_ORG='695d02da-e695-469d-b193-ad71e281484c'
NEW_ORG='a7666b85-6622-4635-a228-ac3a227c6b61'
DEV='9dcd57c0-762f-4ad7-9675-4ea529cf8263'
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4',autocommit=False)
cur=c.cursor()
try:
    cur.execute("UPDATE mgr_cm_node SET organization_id=%s WHERE id=%s",(NEW_ORG,OLD_NODE)); print('node',cur.rowcount)
    cur.execute("UPDATE mgr_cm_node_biz_object SET organization_id=%s WHERE node_id=%s AND is_deleted=0",(NEW_ORG,OLD_NODE)); print('biz col',cur.rowcount)
    cur.execute("UPDATE mgr_cm_node_tag SET organization_id=%s WHERE node_id=%s",(NEW_ORG,OLD_NODE)); print('tag',cur.rowcount)
    cur.execute("UPDATE mgr_dm_device SET assign_to_org_id=%s WHERE id=%s",(NEW_ORG,DEV)); print('device',cur.rowcount)
    # 3 Route cfg_json organizationId
    cur.execute("SELECT id,cfg_json FROM mgr_cm_node_biz_object WHERE node_id=%s AND biz_type='Route' AND is_deleted=0",(OLD_NODE,))
    routes=cur.fetchall()
    for rid,cfg in routes:
        d=json.loads(cfg); d['organizationId']=NEW_ORG
        cur.execute("UPDATE mgr_cm_node_biz_object SET cfg_json=%s WHERE id=%s",(json.dumps(d,ensure_ascii=False),rid))
    print('route cfg',len(routes))
    c.commit()
    print('committed')
except Exception as e:
    c.rollback(); print('ROLLBACK',e); raise
finally:
    c.close()
