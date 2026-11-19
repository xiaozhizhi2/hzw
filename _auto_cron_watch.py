# -*- coding: utf-8
import time, pymysql
def snap():
    c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
    cur=c.cursor(pymysql.cursors.DictCursor); cur.execute("SELECT request_id,status FROM cu_request_log WHERE status IN (0,4)")
    r={x['request_id']:x['status'] for x in cur.fetchall()}; c.close(); return r
last=snap()
for i in range(18):
    time.sleep(5); now=snap()
    changed=[(k,last.get(k),now[k]) for k in set(last)|set(now) if last.get(k)!=now.get(k)]
    print('t+%ds count=%d'%(5*(i+1),len(now)),changed[:10] if changed else 'no change')
    last=now
