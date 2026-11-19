import sys
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
c = SharedBoxClient(timeout=20)

# synservice PATCH valid serial, no tunnel
svc={'cpeList':[{'cpeSerNum':'0S6N8W23YXJ5N','vpnId':'9000',
    'pcList':[{'pcIp':'10.201.10.5','status':'online','change':True}]}]}
print('svc PATCH:', c.syn_service(svc, full=False).text[:400])
print('svc PUT:', c.syn_service(svc, full=True).text[:400])

# synPlan PATCH
plan_patch={'cpeList':[{'cpeSerNum':'0S6N8W23YXJ5N','srcIpList':[{'srcIp':'192.168.10.0/24'}]}],
    'domainList':[{'action':'add','domainName':'google.com'}]}
print('plan PATCH:', c.syn_plan(plan_patch, full=False).text[:400])

# synPlan PUT (full)
plan_put={'cpeList':[{'cpeSerNum':'0S6N8W23YXJ5N','domainList':[
    {'domainName':'google25.com','srcIpList':[{'srcIp':'192.168.19.0/24'}]}]}]}
print('plan PUT:', c.syn_plan(plan_put, full=True).text[:400])

# synPlan bad domain format
bad={'cpeList':[{'cpeSerNum':'0S6N8W23YXJ5N'}],'domainList':[{'action':'add','domainName':'not_a_domain!!!'}]}
print('plan bad domain:', c.syn_plan(bad, full=False).text[:400])
