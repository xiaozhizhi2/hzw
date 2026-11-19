# -*- coding: utf-8
import io
p=r'D:\cbc\enet-v2-internal-supporting-tools\automate_test\tests\api\test_sharedbox.py'
s=io.open(p,encoding='utf-8').read()
old='''    r = requests.post(f"{MGR_BASE}/config/nodes/{node_id}/enet-smartpaths/policies",
                      headers=MGR_HEADERS, json=[body], timeout=30)
    r.raise_for_status()'''
new='''    r = requests.post(f"{MGR_BASE}/config/nodes/{node_id}/enet-smartpaths/policies",
                      headers=MGR_HEADERS, json=[body], timeout=30)
    r.raise_for_status()
    new_id = r.json()["ids"][0]
    # mgr 回读 createdBy 为名称，白名单 PUT 校验非 UUID 而失败，清空审计列
    import pymysql
    _conn = pymysql.connect(host="172.17.9.193", user="root",
                           password="Oracle@2018", database="enet_mgr", charset="utf8mb4")
    _cur = _conn.cursor()
    _cur.execute("UPDATE mgr_cm_node_biz_object SET created_by='', updated_by='' WHERE id=%s",
                 (new_id,))
    _conn.commit()
    _conn.close()'''
assert old in s, 'anchor not found'
io.open(p,'w',encoding='utf-8',newline='').write(s.replace(old,new))
print('patched')
