import requests, time, pymysql
SD='http://172.17.9.192:9213/enetxus/cu-sdwan/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*','Content-Type':'application/json'}
t=time.time()
r=requests.post(SD+'/internal/job/share-box/logs',json={},headers=H,timeout=120)
print('job returned in %.2fs'%(time.time()-t),r.status_code,r.text[:100])
for w in (5,10,20):
    time.sleep(w)
    c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
    cur=c.cursor(); cur.execute("SELECT request_id,status FROM cu_request_log WHERE request_id IN ('ATe3c9941a5','ATc6b6f7469')")
    print('after +%ds:'%w,cur.fetchall()); c.close()
