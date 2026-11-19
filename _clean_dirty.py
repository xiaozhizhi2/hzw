import pymysql
c=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_cu_sdwan',autocommit=False)
cur=c.cursor()
# soft-delete stale vpn row
cur.execute("update cu_cpe_vpn set is_deleted=1 where id='8fd42744-74ed-4ed0-a29e-485b275c917'")
print('vpn rows:',cur.rowcount)
# terminate stuck requests so job never picks them
cur.execute("update cu_request_log set status=3, description='manual cleanup: device/mgr deadlock recovered' where request_id in ('AT8bc93a75d','ATe3c9941a5') and status in (0,2)")
print('req rows:',cur.rowcount)
c.commit()
cur.execute("select request_id,status from cu_request_log where request_id in ('ATc6b6f7469','AT8bc93a75d','ATe3c9941a5')")
print(cur.fetchall())
