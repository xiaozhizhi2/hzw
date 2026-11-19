import pymysql, requests, time
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4',autocommit=False)
cur=c.cursor()
cur.execute("SELECT id,name,state FROM mgr_cm_node WHERE id='01df4d8e-e4c7-4660-96c8-bd04c07ff963'")
print('before:',cur.fetchone())
cur.execute("UPDATE mgr_cm_node SET state='Synchronized' WHERE id='01df4d8e-e4c7-4660-96c8-bd04c07ff963'")
c.commit(); c.close()
SD='http://172.17.9.192:9213/enetxus/cu-sdwan/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*','Content-Type':'application/json'}
time.sleep(1)
t=time.time(); r=requests.post(SD+'/internal/job/share-box/logs',json={},headers=H,timeout=120)
print('job %.2fs'%(time.time()-t),r.status_code,r.text[:60])
for w in (3,8,15):
    time.sleep(w)
    c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
    cur=c.cursor(); cur.execute("SELECT request_id,status,description FROM cu_request_log WHERE request_id IN ('ATe3c9941a5','AT8bc93a75d')")
    print('+%d'%w,cur.fetchall()); c.close()
