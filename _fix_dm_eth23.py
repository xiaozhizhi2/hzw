import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("UPDATE mgr_dm_device_interface SET is_deleted=1 WHERE device_id='9dcd57c0-762f-4ad7-9675-4ea529cf8263' AND name IN ('eth2','eth3')")
c.commit(); print('soft-deleted eth2/eth3 rows',cur.rowcount)
c.close()
