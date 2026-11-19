import pymysql, json
c=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor(pymysql.cursors.DictCursor)
for t in ['cu_cpe_vpn','cu_gateway_vpn','cu_id_correlation','cu_vpn_vrf']:
    cur.execute("SHOW COLUMNS FROM "+t)
    cols=[x['Field'] for x in cur.fetchall()]
    print('===',t,'cols:',cols)
    cur.execute("SELECT * FROM "+t+" WHERE is_deleted=0")
    for r in cur.fetchall():
        print({k:r[k] for k in r if r[k] not in (None,'',0)})
    print()
