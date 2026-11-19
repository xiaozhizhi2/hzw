import json, subprocess, os
log='/var/log/cbc/configd/commission_e7545d61-aa76-44e2-a731-cd66c68891ee.log'
meta=json.load(open(log))
cmds=meta['commandList']
sh=['#!/bin/vbash','source /opt/vyatta/etc/functions/script-template','configure']
sh+=cmds
sh+=['commit','save','exit']
open('/tmp/rebuilt_commission.sh','w').write('\n'.join(sh)+'\n')
os.chmod('/tmp/rebuilt_commission.sh',0o755)
p=subprocess.run(['/bin/vbash','/tmp/rebuilt_commission.sh'],capture_output=True,text=True,timeout=600)
open('/tmp/rebuilt_out.txt','w').write('RC=%s\n--- STDOUT ---\n%s\n--- STDERR ---\n%s'%(p.returncode,p.stdout,p.stderr))
print('RC',p.returncode)
print(p.stdout[-3000:])
print('STDERR',p.stderr[-1500:])
