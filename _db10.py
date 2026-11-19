import pymysql, requests, datetime
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
for rid in ['261111000000021','261111000000022']:
    cur.execute("SELECT status,description FROM cu_request_log WHERE request_id=%s",(rid,))
    print('DB',rid,cur.fetchone())
c.close()
CU='http://172.17.9.192:9213/enetxus/cu-sdwan/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
def env(b,p):
    now=datetime.datetime.now().strftime('%Y%m%d%H%M%S')
    return {'Request':{'BusiCode':b,'BusiParams':p},'PubInfo':{'TransactionId':'AX'+now,'ClientSysID':'SDWAN','TransactionTime':now}}
r=requests.post(CU+'/sharedbox/resultquery',headers=H,json=env('IO_QueryShareBOXResult',{'RequestIds':['261111000000021','261111000000022']}),timeout=20)
for x in r.json()['Response']['RetInfo']['RetList']: print('API',x['RequestID'],x['processID'])
