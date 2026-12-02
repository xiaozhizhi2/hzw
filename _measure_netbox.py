# -*- coding: utf-8 -*-
import time, requests
BASE = "http://172.16.30.171:9203/enetxus/ecr-lcm/v2"
for i in range(6):
    t0 = time.time()
    try:
        r = requests.get(BASE + "/cloud/sites/SH406", params={"type": 2}, timeout=40)
        dt = time.time() - t0
        print("#%d  %s  %.1fs  %s" % (i, r.status_code, dt, str(r.json())[:80]))
    except Exception as e:
        print("#%d  ERROR %.1fs  %s" % (i, time.time()-t0, type(e).__name__))
