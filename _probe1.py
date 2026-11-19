import requests, json, datetime

BASE='http://172.17.9.192:9213/enetxus/cu-sdwan/v2'
H={'Content-Type':'application/json'}

def pubinfo():
    now=datetime.datetime.now().strftime('%Y%m%d %H%M%S')
    return {'TransactionId':'AX'+datetime.datetime.now().strftime('%Y%m%d%H%M%S'),
            'ClientSysID':'SDWAN','TransactionTime':now}

def envelope(busicode, params):
    return {'Request':{'BusiCode':busicode,'BusiParams':params},'PubInfo':pubinfo()}

# 1) add against cpegw (no sxt_nni_ip tag) -> expect resCode 103
box={'RequestID':'261111000000001','boxSerNum':'0S6N8W23YXJ5N','custVPNID':'9001',
     'gwDevID':'58.240.53.1','portName':'eth1','vlanId':3001,
     'localIp':'10.201.254.1/30','peerIp':'10.201.254.2/30',
     'vxlanSrcIp':'100.149.10.19','vxlanDstIp':'100.94.10.218',
     'lanRouteList':['10.201.1.0/24','10.201.2.0/24'],'vpnBandWidth':100}
r=requests.post(BASE+'/sharedbox/add',headers=H,json=envelope('IO_AddShareBOXRes',{'BOXResList':[box]}),timeout=30)
print('ADD(no tag)',r.status_code); print(json.dumps(r.json(),ensure_ascii=False,indent=1))

# 2) resultquery with a non-existent RequestID
rq=envelope('IO_QueryShareBOXResult',{'RequestIds':['NOTEXIST123']})
r=requests.post(BASE+'/sharedbox/resultquery',headers=H,json=rq,timeout=30)
print('QUERY(unknown)',r.status_code); print(json.dumps(r.json(),ensure_ascii=False,indent=1))
