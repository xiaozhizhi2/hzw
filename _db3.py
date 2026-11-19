import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan')
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute('SHOW COLUMNS FROM cu_cpe_vpn')
print('cols:', [r['Field'] for r in cur.fetchall()])
cur.execute('SELECT * FROM cu_cpe_vpn')
for r in cur.fetchall():
    print('=== serial:', r.get('serial_num'))
    for k,v in r.items():
        if k in ('id','serial_num'): continue
        print(' ',k,'=', (str(v)[:400] if v is not None else None))
