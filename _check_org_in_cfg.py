import json
out=json.load(open(r'D:\cbc\hzw\_old_cpegw_biz_dump.json',encoding='utf-8'))
OLD_ORG='695d02da-e695-469d-b193-ad71e281484c'
for o in out:
    s=json.dumps(o,ensure_ascii=False)
    if OLD_ORG in s:
        print(o['biz_type'],o['name'],'contains old org')
import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT id,name,organization_id,biz_cfg_json FROM mgr_cm_node WHERE id=%s",('394cd95a-3ab3-46be-8e93-dd136915b53a',))
r=cur.fetchone()
print('node biz_cfg has old org:',OLD_ORG in (r[3] or ''))
c.close()
