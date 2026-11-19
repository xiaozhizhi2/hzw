import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
ids={'ref':'e72a7a24-9a91-426d-a9fa-c31fb332fa6d','my':'394cd95a-3ab3-46be-8e93-dd136915b53a'}
data={}
for k,nid in ids.items():
    cur.execute("SELECT name,biz_type,cfg_json FROM mgr_cm_node_biz_object WHERE node_id=%s AND is_deleted=0",(nid,))
    data[k]={}
    for name,bt,cj in cur.fetchall():
        data[k].setdefault(bt,[]).append(name)
alltypes=sorted(set(data['ref'])|set(data['my']))
for bt in alltypes:
    r=set(data['ref'].get(bt,[])); m=set(data['my'].get(bt,[]))
    if r!=m:
        print(bt,'only_ref=',r-m,'only_my=',m-r)
    else:
        print(bt,'same names',len(r))
c.close()
