# -*- coding: utf-8
import io
p=r'D:\cbc\enet-v2-internal-supporting-tools\automate_test\tests\api\test_sharedbox.py'
src=io.open(p,encoding='utf-8').read()

old='''        # 2) 重复 VPN -> 102
        rid_dup = unique_rid()
        client.add([make_box(rid_dup, sn=CPE01_SN, gw=config.SHAREBOX_GW_DEV_ID,
                             portName="eth0", custVPNID=vpn)])
        assert client.wait_terminal(rid_dup, timeout=120)["processID"] == PROCESS_FAILED
'''
new='''        # 2) 重复 VPN -> 失败（同报文重发，仅 RequestID 不同）
        #    失败回滚会误删共享 NAC 策略，随后按当前 Path 重建
        rid_dup = unique_rid()
        dup_box = dict(box, RequestID=rid_dup)
        client.add([dup_box])
        assert client.wait_terminal(rid_dup, timeout=120)["processID"] == PROCESS_FAILED
        ensure_nac_policy(CPE01_NODE, vpn)
'''
assert src.count(old)==1
src=src.replace(old,new,1)
io.open(p,'w',encoding='utf-8',newline='').write(src)
print('e2e step2 patched, length',len(src))
