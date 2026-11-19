import pymysql, uuid, datetime
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
newid=str(uuid.uuid4()); now=datetime.datetime.utcnow()
cur.execute("""INSERT INTO mgr_cm_node_biz_object
 (id,name,node_id,biz_type,cfg_json,organization_id,is_deleted,created_by,created_time,updated_by,updated_time)
 VALUES (%s,'VRFDefault','394cd95a-3ab3-46be-8e93-dd136915b53a','VRFDefault','{"bindToAll": false}',
 '695d02da-e695-469d-b193-ad71e281484c',0,'automate@test.com',%s,'automate@test.com',%s)""",
 (newid,now,now))
c.commit(); print('inserted',newid)
c.close()
