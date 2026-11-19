import requests, json, datetime
CU='http://172.17.9.192:9213/enetxus/cu-sdwan/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
def env(b,p):
    now=datetime.datetime.now().strftime('%Y%m%d %H%M%S')
    return {'Request':{'BusiCode':b,'BusiParams':p},'PubInfo':{'TransactionId':'AX'+now.replace(' ',''),'ClientSysID':'SDWAN','TransactionTime':now}}
r=requests.post(CU+'/sharedbox/resultquery',headers=H,json=env('IO_QueryShareBOXResult',{'RequestIds':['261111000000010']}),timeout=20)
print('result:',r.json()['Response']['RetInfo']['RetList'])
