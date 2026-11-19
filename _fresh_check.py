import requests, pymysql
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
d=requests.get(f'{MGR}/nodes/01df4d8e-e4c7-4660-96c8-bd04c07ff963',headers=H,timeout=30).json()
print('node syncState',d['syncState'],'updated',d['updatedTime'])
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT result,message,created_time FROM mgr_sbim_operation_task_log ORDER BY created_time DESC LIMIT 8")
for r in cur.fetchall(): print(r)
cur.execute("SELECT id,status,pending_task_id,description,updated_time FROM mgr_sbim_operation WHERE device_id='90746bde-f9ad-43b7-9b17-a1880beee3cc' AND is_deleted=0")
for r in cur.fetchall(): print('OP',r)
c.close()
