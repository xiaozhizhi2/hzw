import requests, pymysql, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
N='394cd95a-3ab3-46be-8e93-dd136915b53a'
r=requests.get(f'{MGR}/nodes?pageNum=1&pageSize=50',headers=H,timeout=30)
for n in r.json()['rows']:
    if n['id']==N: print('node org=',n.get('organizationId'),n.get('name'))
r=requests.get(f'{MGR}/config/nodes/{N}/candidate',headers=H,timeout=30)
print('candidate',r.status_code,len(r.text),'172.17.12.26 in:', '172.17.12.26' in r.text)
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
OLD='695d02da-e695-469d-b193-ad71e281484c'
cur.execute("SELECT COUNT(*) FROM mgr_cm_node WHERE id=%s AND organization_id=%s",(N,OLD)); print('mgr_cm_node old org rows=',cur.fetchone()[0])
for t in ('mgr_cm_node_biz_object','mgr_cm_node_tag'):
    cur.execute(f"SELECT COUNT(*) FROM {t} WHERE node_id=%s AND organization_id=%s AND is_deleted=0",(N,OLD))
    print(t,'old org rows=',cur.fetchone()[0])
cur.execute("SELECT assign_to_org_id FROM mgr_dm_device WHERE id=%s",('9dcd57c0-762f-4ad7-9675-4ea529cf826',))
print('device assign=',cur.fetchone()[0])
c.close()
