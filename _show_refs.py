import json
out=json.load(open(r'D:\cbc\hzw\_old_cpegw_biz_dump.json',encoding='utf-8'))
idset={o['id'] for o in out}
import re
for o in out:
    s=json.dumps(o['cfg'],ensure_ascii=False)
    refs=set(re.findall(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}',s))
    internal=refs&idset
    if internal:
        print('====',o['biz_type'],o['name'])
        for i in internal:
            tgt=[x for x in out if x['id']==i][0]
            print('   ref',i,'->',tgt['biz_type'],tgt['name'])
