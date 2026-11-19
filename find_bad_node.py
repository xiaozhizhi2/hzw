#!/usr/bin/env python3
import subprocess, json
from vyos.configsource import ConfigSourceString
from vyos.config import Config
from vyos.configdiff import get_config_diff
from vyos.xml_ref import owner
from vyos.configdiff import dict_to_key_paths
from itertools import chain

def sh(args):
    return subprocess.run(['/bin/vbash','-c',args],capture_output=True,text=True).stdout

active = sh('cli-shell-api --show-active-only --show-show-defaults --show-ignore-edit showConfig')
working = sh('cli-shell-api --show-working-only --show-show-defaults --show-ignore-edit showConfig')
print('active len',len(active),'working len',len(working))
cs = ConfigSourceString(running_config_text=active, session_config_text=working)
cfg = Config(config_source=cs)
D = get_config_diff(cfg)
d = D._diff_dict
bad=[]
for p in chain(dict_to_key_paths(d['sub']), dict_to_key_paths(d['add'])):
    try:
        owner(p, with_tag=True)
    except Exception as e:
        bad.append((p,str(e)))
print('BAD PATHS:',len(bad))
for p,e in bad[:40]:
    print(' ',p,'=>',e)
