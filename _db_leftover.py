import pymysql, json
SN="0S6M1M1M1AEXJGA"
NODES=("01df4d8e-e4c7-4660-96c8-bd04c07ff963","3aecda28-5610-4aee-83cf-a0c31215e24d")
def q(db,sql,args=None):
    c=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database=db)
    cur=c.cursor(pymysql.cursors.DictCursor); cur.execute(sql,args); rows=cur.fetchall(); c.close(); return rows
print("=== enet_mgr: node rows ===")
for r in q("enet_mgr","select id,name,state,is_deleted from mgr_cm_node where id in %s or name like %s",(NODES,'%sharedcpe01%')):
    print(json.dumps(r,ensure_ascii=False,default=str))
print("=== enet_mgr: dm device rows ===")
for r in q("enet_mgr","select id,device_sn,task_state,is_deleted from mgr_dm_device where device_sn=%s",(SN,)):
    print(json.dumps(r,ensure_ascii=False,default=str))
print("=== enet_mgr: biz objects for nodes ===")
for r in q("enet_mgr","select id,node_id,is_deleted from mgr_cm_node_biz_object where node_id in %s",(NODES,)):
    print(json.dumps(r,ensure_ascii=False,default=str))
print("=== enet_mgr: sbim for sn ===")
for r in q("enet_mgr","select id,device_id,status,is_deleted from mgr_sbim_operation where device_id=%s",(SN,)):
    print(json.dumps(r,ensure_ascii=False,default=str))
print("=== enet_cu_sdwan: active cpe vpn ===")
for r in q("enet_cu_sdwan","select id,serial_num,cust_vpn_id,status,is_deleted from cu_cpe_vpn where serial_num=%s and is_deleted=0",(SN,)):
    print(json.dumps(r,ensure_ascii=False,default=str))
print("done")
