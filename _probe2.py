import requests, json, datetime
BASE='http://172.17.9.192:9213/enetxus/cu-sdwan/v2'
def env(b,p):
    now=datetime.datetime.now().strftime('%Y%m%d %H%M%S')
    return {'Request':{'BusiCode':b,'BusiParams':p},'PubInfo':{'TransactionId':'AX'+now.replace(' ',''),'ClientSysID':'SDWAN','TransactionTime':now}}
ids=['100001601110005','100001601110004','261111000000001']
r=requests.post(BASE+'/sharedbox/resultquery',json=env('IO_QueryShareBOXResult',{'RequestIds':ids}),timeout=20)
for x in r.json()['Response']['RetInfo']['RetList']:
    print(x['RequestID'],'processID=',x['processID'],'resCode=',x['resCode'],'resmsg=',x['resmsg'])
