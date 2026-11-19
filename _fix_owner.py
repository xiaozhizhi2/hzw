import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("UPDATE mgr_dm_device SET owner_id='695d02da-e695-469d-b193-ad71e281484c' WHERE id='9dcd57c0-762f-4ad7-9675-4ea529cf8263'")
c.commit(); print('owner_id set')
c.close()
