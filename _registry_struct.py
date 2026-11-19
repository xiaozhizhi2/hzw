# -*- coding: utf-8 -*-
import pymysql
conn = pymysql.connect(host="172.17.9.193", user="root", password="Oracle@2018",
                       database="enet_job", charset="utf8mb4",
                       cursorclass=pymysql.cursors.DictCursor)
cur = conn.cursor()
cur.execute("DESCRIBE enet_job_registry")
print("columns:", [r["Field"] for r in cur.fetchall()])
cur.execute("SELECT * FROM enet_job_registry")
for r in cur.fetchall():
    print(r)
conn.close()
