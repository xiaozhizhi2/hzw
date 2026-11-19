import requests, pymysql, json
M='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
node='01df4d8e-e4c7-4660-96c8-bd04c07ff963'
n=requests.get(f'{M}/nodes/{node}',headers=H,timeout=30).json()
print('NODE:',n.get('syncState'),n.get('onlineState'),n.get('bindState'))
c=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr')
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("select id,name,state,service_state from mgr_cm_node where id=%s",node)
print(cur.fetchone())
cur.execute("select id,task_state,additional_info from mgr_dm_device where id='90746bde-f9ad-43b7-9b17-a1880beee3cc'")
r=cur.fetchone(); print('device task_state:',r['task_state'])
