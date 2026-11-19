# -*- coding: utf-8
import io
P=r'D:/cbc/enet-v2-internal-supporting-tools/automate_test/tests/api/test_sharedbox.py'
s=io.open(P,encoding='utf-8').read()
R=[
 ('        assert client.wait_terminal(base["RequestID"], timeout=180)["processID"] == PROCESS_SUCCESS\n        wait_synchronized(CPE01_NODE)',
  '        assert client.wait_terminal(base["RequestID"], timeout=180)["processID"] == PROCESS_SUCCESS\n        log("LAN 基线 add 成功", "PASS")\n        wait_synchronized(CPE01_NODE)'),
 ('            assert client.wait_terminal(conflict["RequestID"], timeout=120)["processID"] == PROCESS_FAILED\n        finally:',
  '            assert client.wait_terminal(conflict["RequestID"], timeout=120)["processID"] == PROCESS_FAILED\n            log("同网段 LAN 冲突被拒，processID=3", "PASS")\n        finally:'),
 ('        client.add([box])\n        assert client.wait_terminal(rid_add, timeout=180)["processID"] == PROCESS_SUCCESS\n',
  '        client.add([box])\n        assert client.wait_terminal(rid_add, timeout=180)["processID"] == PROCESS_SUCCESS\n        log("步骤1 开通成功", "PASS")\n'),
 ('        assert client.wait_terminal(rid_dup, timeout=120)["processID"] == PROCESS_FAILED\n        ensure_nac_policy(CPE01_NODE, vpn)',
  '        assert client.wait_terminal(rid_dup, timeout=120)["processID"] == PROCESS_FAILED\n        log("步骤2 重复 VPN 按预期失败", "PASS")\n        ensure_nac_policy(CPE01_NODE, vpn)'),
 ('        assert client.wait_terminal(rid_band, timeout=120)["processID"] == PROCESS_SUCCESS\n        wait_synchronized(CPE01_NODE)',
  '        assert client.wait_terminal(rid_band, timeout=120)["processID"] == PROCESS_SUCCESS\n        log("步骤3 带宽更新成功", "PASS")\n        wait_synchronized(CPE01_NODE)'),
 ('        assert client.wait_terminal(rid_sub1, timeout=120)["processID"] == PROCESS_SUCCESS\n        wait_synchronized(CPE01_NODE)',
  '        assert client.wait_terminal(rid_sub1, timeout=120)["processID"] == PROCESS_SUCCESS\n        log("步骤4 Subnet 增量更新成功", "PASS")\n        wait_synchronized(CPE01_NODE)'),
 ('        assert client.wait_terminal(rid_sub2, timeout=120)["processID"] == PROCESS_SUCCESS\n',
  '        assert client.wait_terminal(rid_sub2, timeout=120)["processID"] == PROCESS_SUCCESS\n        log("步骤4 Subnet 全量更新成功", "PASS")\n'),
 ('        assert client.wait_terminal(rid_ip, timeout=120)["processID"] == PROCESS_FAILED\n',
  '        assert client.wait_terminal(rid_ip, timeout=120)["processID"] == PROCESS_FAILED\n        log("步骤5 子接口 IP 冲突按预期失败", "PASS")\n'),
 ('        client.delete([{"RequestID": rid_del, "boxSerNum": CPE01_SN, "custVPNID": vpn}])\n        assert client.wait_terminal(rid_del, timeout=180)["processID"] == PROCESS_SUCCESS\n',
  '        client.delete([{"RequestID": rid_del, "boxSerNum": CPE01_SN, "custVPNID": vpn}])\n        assert client.wait_terminal(rid_del, timeout=180)["processID"] == PROCESS_SUCCESS\n        log("步骤6 关闭成功，全生命周期完成", "PASS")\n'),
]
for i,(a,b) in enumerate(R):
    assert a in s and s.count(a)==1, (i,a[:50])
    s=s.replace(a,b,1)
io.open(P,'w',encoding='utf-8').write(s)
print('e2e/lan logs added')
