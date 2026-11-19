import sys
sys.path.insert(0,'/usr/lib/python3/dist-packages')
from vyos.configsource import ConfigSourceString
from vyos.config import Config
from vyos.configdiff import get_config_diff
from vyos.utils.dict import dict_to_key_paths
from vyos.xml_ref import owner

# worst case: empty running config, full candidate session -> all paths are "add"
cand=open('/tmp/candidate.boot').read()
cs=ConfigSourceString(running_config_text='', session_config_text=cand)
cfg=Config(config_source=cs)
D=get_config_diff(cfg)
d=D._diff_dict
add=list(dict_to_key_paths(d['add'])); sub=list(dict_to_key_paths(d['sub']))
print('ADD',len(add),'SUB',len(sub))
bad=[]
for p in add+sub:
    try: owner(list(p),with_tag=True)
    except Exception as e: bad.append((list(p),str(e)))
print('BAD',len(bad))
for p,e in bad: print('BAD:',p,e)
