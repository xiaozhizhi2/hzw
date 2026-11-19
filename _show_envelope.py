import sys, json
sys.path.insert(0,r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
box={"peerIp":"100.201.254.6/30","vlanId":346,"gwDevID":"172.17.12.26","localIp":"100.201.254.5/30",
 "portName":"eth0","RequestID":"x","boxSerNum":"0S6M1M1AEXJGA","custVPNID":"222",
 "lanRouteList":["100.201.5.0/24","100.201.6.0/24"],"vpnBandWidth":30}
print(json.dumps(SharedBoxClient.build_envelope("IO_AddShareBOXRes",{"BOXResList":[box]}),ensure_ascii=False,indent=1))
