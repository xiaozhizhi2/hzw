import requests, pymysql, json, uuid
B='http://172.17.9.194:3000'; SN='0S6M1M1M1AEXJGA'
def run(cmd,t=60):
    cid='diag-'+uuid.uuid4().hex[:10]
    r=requests.post(f'{B}/enetos/v1/nodes/{SN}/shell/command',json={'apiMode':'sync','commandLine':cmd,'commandMode':'sync','needOutput':True,'commissionId':cid},timeout=t)
    d=r.json().get('data',r.json())
    print('###',cmd); print(d.get('commandStdout','')[:1500]); print('ERR:',d.get('commandExeErr',''))
run('ls -la /tmp/enet-configd-job.lock 2>&1; cat /tmp/enet-configd-job.lock 2>/dev/null')
c=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr')
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("select id,operate_type,status,retry_quantity,description,created_time from mgr_sbim_operation where device_id='90746bde-f9ad-43b7-9b17-a1880beee3cc' and is_deleted=0 order by created_time")
print('=== sbim')
for r in cur.fetchall(): print(json.dumps(r,ensure_ascii=False,default=str))
c2=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_cu_sdwan')
cu=c2.cursor(pymysql.cursors.DictCursor)
cu.execute("select request_id,status,description from cu_request_log where request_id in ('AT70c46766b','AT5f77d44c3')")
print('=== req')
for r in cu.fetchall(): print(json.dumps(r,ensure_ascii=False,default=str))
