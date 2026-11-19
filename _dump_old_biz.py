import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT id,name,biz_type,cfg_json,eav_cfg_json FROM mgr_cm_node_biz_object WHERE node_id=%s AND is_deleted=0 ORDER BY biz_type",('394cd95a-3ab3-46be-8e93-dd136915b53a',))
rows=cur.fetchall()
out=[]
for id,name,biz,cfg,eav in rows:
    out.append({'id':id,'name':name,'biz_type':biz,'cfg':json.loads(cfg) if cfg else None,'eav':json.loads(eav) if eav else None})
with open(r'D:\cbc\hzw\_old_cpegw_biz_dump.json','w',encoding='utf-8') as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print('dumped',len(out))
# 检查 cfg 里引用 id 的字段
import re
idset={r[0] for r in rows}
for o in out:
    s=json.dumps(o['cfg'],ensure_ascii=False)
    refs=set(re.findall(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}',s))
    internal=refs&idset
    if internal:
        print(o['biz_type'],o['name'],'->',len(internal))
c.close()
