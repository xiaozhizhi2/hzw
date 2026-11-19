# -*- coding: utf-8
import requests, pymysql
# 1) 9213 连通性
try:
    r=requests.post("http://172.17.9.192:9213/enetxus/cu-sdwan/v2/internal/job/share-box/logs",
                    data="",timeout=10)
    print("9213 job endpoint:",r.status_code,r.text[:80])
except Exception as e:
    print("9213 err:",repr(e))
# 2) 失败请求与当前 VPN 9952 落库情况
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",
                  database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor()
cur.execute("""SELECT request_id,biz_code,description,status,created_time FROM cu_request_log
 WHERE request_id IN ('AT0b0a19e89','ATd922fe952','AT7abd33257') OR created_time >= '2026-11-17 10:55:00'
 ORDER BY id""")
print("--- request logs ---")
for x in cur.fetchall(): print(x)
cur.execute("SELECT id,serial_num,cust_vpn_id,status,is_deleted FROM cu_cpe_vpn WHERE cust_vpn_id='9952'")
print("--- cu_cpe_vpn 9952 ---")
for x in cur.fetchall(): print(x)
c.close()
