import pymysql, json
c=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr',autocommit=False)
cur=c.cursor(pymysql.cursors.DictCursor)
node='01df4d8e-e4c7-4660-96c8-bd04c07ff963'
cur.execute("select id,name,state,service_state,binding_state from mgr_cm_node where id=%s",node)
print('BEFORE:',cur.fetchone())
# soft-delete stuck ConfSync ops
cur.execute("update mgr_sbim_operation set is_deleted=1 where id in (%s,%s)",
            ('e17a3b64-84b6-441e-87c0-051c72d75da0','721e5349-0d88-4d92-b781-cee85d3d81f6'))
print('ops rows:',cur.rowcount)
# reset node state to Unsynchronized so fresh sync can run
cur.execute("update mgr_cm_node set state='Unsynchronized' where id=%s",node)
print('node rows:',cur.rowcount)
c.commit()
cur.execute("select id,name,state from mgr_cm_node where id=%s",node)
print('AFTER:',cur.fetchone())
cur.execute("select id,status from mgr_sbim_operation where device_id='90746bde-f9ad-43b7-9b17-a1880beee3cc' and is_deleted=0")
print('active ops:',cur.fetchall())
