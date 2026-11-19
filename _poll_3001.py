import pymysql, time, requests
SD='http://172.17.9.192:9213/enetxus/cu-sdwan/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*','Content-Type':'application/json'}
for i in range(12):
    c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
    cur=c.cursor(); cur.execute("SELECT status,description FROM cu_request_log WHERE request_id='ATe3c9941a5'")
    print(i,cur.fetchone()); c.close()
    if i in (3,7):
        r=requests.post(SD+'/internal/job/share-box/logs',json={},headers=H,timeout=120); print('  job',r.status_code,r.text[:50])
    time.sleep(5)
