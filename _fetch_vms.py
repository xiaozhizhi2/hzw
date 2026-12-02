# -*- coding: utf-8 -*-
import json, requests
BASE = "http://172.16.30.171:9203/enetxus/ecr-lcm/v2"
r = requests.get(BASE + "/vms", params={"pageNum":1,"pageSize":50}, timeout=25)
r.raise_for_status()
data = r.json()
json.dump(data, open(r"D:\cbc\hzw\_test_vms_list.json","w",encoding="utf-8"), ensure_ascii=False, indent=2)
rows = data.get("rows", data if isinstance(data,list) else [])
print("total:", data.get("total") if isinstance(data,dict) else len(rows))
# 找一个 Started 的单网口 ecr 看完整字段
for row in rows:
    if row.get("instanceState")=="Started" or row.get("state")=="Started":
        print(json.dumps(row, ensure_ascii=False, indent=1)[:3500])
        break
