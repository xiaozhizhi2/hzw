#!/usr/bin/env python3
import subprocess
from vyos.configsource import ConfigSourceString
from vyos.config import Config
from vyos.configdiff import get_commit_scripts
ENV = subprocess.run(['cli-shell-api','getSessionEnv','1111542'],capture_output=True,text=True).stdout
def sh(c):
    return subprocess.run(['/bin/vbash','-c',ENV+'\n'+c],capture_output=True,text=True).stdout
active = sh('cli-shell-api --show-active-only --show-show-defaults --show-ignore-edit showConfig')
working = sh('cli-shell-api --show-working-only --show-show-defaults --show-ignore-edit showConfig')
cs = ConfigSourceString(running_config_text=active, session_config_text=working)
cfg = Config(config_source=cs)
try:
    scripts = get_commit_scripts(cfg)
    print('COMMIT SCRIPTS OK:',len(scripts))
    for s in scripts: print(' ',s)
except Exception as e:
    import traceback; traceback.print_exc()
