# -*- coding: utf-8
import io
p=r'D:\cbc\enet-v2-internal-supporting-tools\automate_test\tests\api\test_sharedbox.py'
s=io.open(p,encoding='utf-8').read()
old='''class TestLanConflict:
    @pytest.mark.xfail(strict=False,
                       reason="后端缺陷#3: 规范要求 resCode115 LAN网段冲突拦截，实际未校验而开通成功")
    def test_lan_route_overlap_rejected(self, client):
        base = make_box(unique_rid(), sn=CPE01_SN, gw=config.SHAREBOX_GW_DEV_ID, portName="eth0")
        client.add([base])
        assert client.wait_terminal(base["RequestID"], timeout=180)["processID"] == PROCESS_SUCCESS
        conflict = make_box(unique_rid(), sn=CPE01_SN, gw=config.SHAREBOX_GW_DEV_ID,
                            portName="eth0", lanRouteList=base["lanRouteList"])'''
new='''class TestLanConflict:
    def test_lan_route_overlap_rejected(self, client):
        base = make_box(unique_rid(), sn=CPE01_SN, gw=config.SHAREBOX_GW_DEV_ID, portName="eth0")
        client.add([base])
        assert client.wait_terminal(base["RequestID"], timeout=180)["processID"] == PROCESS_SUCCESS
        wait_synchronized(CPE01_NODE)
        conflict = make_box(unique_rid(), sn=CPE01_SN, gw=config.SHAREBOX_GW_DEV_ID,
                            portName="eth0", lanRouteList=base["lanRouteList"])'''
assert old in s
s=s.replace(old,new)
io.open(p,'w',encoding='utf-8',newline='').write(s)
print('patched')
