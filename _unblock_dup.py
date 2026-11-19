import pymysql, requests, time
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4',autocommit=False)
cur=c.cursor()
cur.execute("SELECT request_id,status,description FROM cu_request_log WHERE request_id='ATc6b6f7469'")
print('before:',cur.fetchone())
# 该重复请求无任何产物，本应 102 失败；将卡死的瞬时态手动置为失败以解除 job 阻塞
cur.execute("UPDATE cu_request_log SET status=3, description='manual cleanup: stuck transient (expected 102 duplicate)' WHERE request_id='ATc6b6f7469'")
c.commit()
cur.execute("SELECT request_id,status FROM cu_request_log WHERE request_id='ATc6b6f7469'")
print('after:',cur.fetchone())
c.close()
SD='http://172.17.9.192:9213/enetxus/cu-sdwan/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*','Content-Type':'application/json'}
t=time.time(); r=requests.post(SD+'/internal/job/share-box/logs',json={},headers=H,timeout=120)
print('job in %.2fs'%(time.time()-t),r.status_code,r.text[:100])
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor(); cur.execute("SELECT request_id,status,description FROM cu_request_log WHERE request_id='ATe3c9941a5'")
print('3001 now:',cur.fetchone()); c.close()
