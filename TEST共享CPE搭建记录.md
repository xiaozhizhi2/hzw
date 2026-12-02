# TEST 共享 CPE 环境搭建记录（2026-11-30）

## 环境端点
- 平台：https://enetxus-oidc-test.cbccom.cn
- ecr-lcm 直连：http://172.16.30.171:9203；OpenAPI：/v3/api-docs
- 网关代理前缀（带身份头用这个）：/api/enetxus/ecr-lcm/v2
- 集群 cluster：id=9，name=SH406-RND，site=SH406
- 镜像：eNetOS-2308-R3P3-251230
- 规格模板：2Core/2G id=1db7e77f-5a7a-11ed-a93a-0050568d69ef
- 前缀：prefixId=19 172.17.13.0/24 Internet（VLAN SH406_RND_V82_Internet，GW .1）；prefixId=1 192.168.109.0/24 PDIA-BGP
- cu-sdwan 9213 已启动；ccc 9209；vnfm 9215

## 创建报文要点（OpenAPI VmAddVO 权威）
- 接口数组字段名：`ethNumBindIpAddressId`（不是 ethNumBindIpAddress，后者是回显字段，用错会报 "choose at least one interface"）
- 接口子对象：ethNum、ipAddress（带掩码，数组）、netBoxPrefixId、networkPrefix、networkLineNumber
- 磁盘字段：`disk`；规格模板：`instanceTemplateId`
- 必填：applicant、clustersId、clustersName、expiryDate、imageVersion、name、users
- 网关请求头：Authorization=Bearer <localStorage.token>、ArnOrganizationId=<selectedArnOrganizationId>、OrganizationId=*

## 已建实例（TEST 换名后，均在共用 vCenter）
- R-RNDTest-ECR-tsharedcpe01（共享 CPE，单网口）：id=5bea9f98-4f70-4241-be92-623d587e52b9，eth0=172.17.13.40/24，MAC 00:50:56:a4:5b:4d，SN 005056A45B4D，平台 Started，SSH 6188 已通
- R-RNDTest-ECR-tsharedcpegw（POP 网关，双网口）：id=a8c80e4a-7f03-44f4-b6ff-0a86db9bf1b0，eth0=172.17.13.41/24（prefix 19）、eth1=192.168.109.41/24（prefix 1），disk 20G；平台态仍 In Progress（回调慢），但 ping/SSH 6188 实际已通
- SSH 凭据：user=enet，password=eNetinit@2135，port=6188（初始密码仍有效，paramiko 验证通过）
- 办公网到 172.17.13 网段仅 ICMP + 6188，22/443 等被 ACL 拦截
- 旧 Failed 实例 R-RNDTest-ECR-sharedcpe01（id=640d2bce，.30）保留，正常删不掉
- IP 残留：.25/.27/.28/.31（netbox 失败请求残留）

## 入网结果（device_to_enrolled.py，device-type=ecr）
- tsharedcpe01：persistent SN=0SCTRQZ92WMT2，GR deviceId=71161afc-6e07-4b2c-b4d3-faadf8627cfc，dmDeviceId=8f93ef3e-ada9-4391-85d5-6411443edc1f，state=enrolled，controller=defaultCtrl
- tsharedcpegw：persistent SN=0SCTS6DZ2WPBG，GR deviceId=3c7a5dc0-419f-4c02-aeb0-9459d2da3c2f，dmDeviceId=8218ba84-c407-4229-a64d-b9b244d98b3c，state=enrolled，controller=defaultCtrl（反向隧道已 Connected）
- 说明：入网用 GR 生成的 persistent SN 覆盖 VM 自带 SN；enrolled 后隧道初始 Disconnected 属正常，后续由控制器建立
- 入网后平台安全策略自动轮换 enet 密码（初始密码失效，两台均然），后续管理走控制器反向隧道，无需本地 SSH

## Node 搭建（automate_test 组织，节点模板 automate_test id=5a33db4c）
- tsharedcpe01-node：id=8188efee-a0c6-4fb4-b094-d2865fe7b1f2，单网口，绑设备 8f93ef3e，bindState=Managed，online Up
- tsharedcpegw-node：id=3abea657-fc91-41cf-b70f-f43a8d02f2cb，双网口，绑设备 8218ba84，bindState=Managed，online Up
- cpegw 双网口绑定坑：设备默认型号 VX（eb19b305）只定义 1 个 eth0，硬件 inventory 也只有 eth0，直接绑双网口节点报 "2 > 1"。解法：①设备型号改 ECR1（d1e336e，双 eth）；②updateDeviceHardwareInfo 给硬件快照补 eth1；再绑定即成功
- 物理口已配（MGR_OUT /config/nodes/{id}/interfaces/ethernets PUT）：cpe01 eth0=WAN 172.17.13.40/24；cpegw eth0=WAN 172.17.13.41/24、eth1=LAN 192.168.109.41/24；两节点已同步到 Synchronized
- cpegw 节点 tag：sxt_nni_ip=172.168.213.11、vxlanSrcIp=100.149.10.19、vxlanDstIp=100.94.10.218

## 根因（已确认）
1. **vCenter 同名冲突（建机失败根因）**：DEV/TEST 共用同一个 VMware vCenter。DEV 已建 R-RNDTest-ECR-sharedcpe01 / R-RNDTest-ECR-sharedcpegw（见 DEV 记录），TEST 再用同名会在 vCenter 冲突，后端笼统报 "connection error with the cloud platform"。
   - 方案：TEST 改用独立名字，拟 R-RNDTest-ECR-tsharedcpe01 / R-RNDTest-ECR-tsharedcpegw（t=test）。
2. **netbox 当前完全不可用（硬阻塞）**：从间歇慢（冷查询 20-100s、408）恶化到 GET/POST 全部超时，POST 内部 netbox 实时查询稳定 60s 超时，预热 GET 也无法绕过（写路径走强制实时查询）。netbox 不对外暴露，无服务器/日志权限，需运维恢复。
3. 失败请求在 netbox 留 IP 残留（报 IP is being used），换 IP 可绕过；已用 .30，历史残留 .25/.27/.28，拟新设备用 .31 起。
4. **用例 7-9 异步挂起根因（当前阻塞）：cu-sdwan 后台异步处理线程/调度器未运行。**
   - 实测：add 同步受理正常，请求入库即 status=4（TRANSIENT），但连续观察 170s 以上节点始终 Synchronized、无子接口、无 retry count、无 taskInfo，工作线程零动作；最早请求已挂 90+ 分钟，TEST 全部 14 条异步请求无一到终态 1/3（无一次成功）。
   - 对照 DEV：后台调度器约 40s 完成首次处理、写 "retry count"，每约 28s 重试，2 次后转 status=2；证明 DEV 有周期驱动的工作线程，TEST 缺失。
   - 已排除：请求报文（与 DEV 逐字段一致）、节点物理口/同步（已配且 Synchronized）、mgr 建子接口 REST（手动 POST 201/0.3s 正常）、手动 run_job（HTTP 触发两端都只返回 Success，不直接处理，真正执行靠后台调度）。
   - 性质：服务运行时故障（线程池阻塞/调度器或 bean 未启动/执行器未注册），黑盒接口无法修复，需运维查容器/日志或重启 cu-sdwan（9213）。

## 待运维处理
- 排查/重启 cu-sdwan 服务（9213）：后台异步调度器未运行，导致所有 add 卡 status=4，用例 7-9 无法推进；重启后需复验请求能到终态 1/3
- 恢复 netbox 服务（当前任何 VM 操作都被它挡住）
- 确认 TEST 换名方案（tsharedcpe01/tsharedcpegw）

## 待办（netbox 恢复后）
- 删除 Failed 旧实例，用新名字 tsharedcpe01 建 cpe01；再建 tsharedcpegw（双网口 eth0 用 prefix 19、eth1 用 prefix 1）
- 设备入网（device_to_enrolled.py，需新虚机 SSH 凭据）
- Node 配置与测试数据
- 回填 config.py.test 的 SHAREBOX_E2E_ENABLED / SHAREBOX_GW_DEV_ID

---

# 2026-12-01 进展：环境跑通，test_sharedbox.py 1 passed

## processID 口径修正（DEV/TEST 双环境黑盒实测）
- 0 WAITING 待处理；1 SUCCESS 成功；**2 COMPLETED_FAILURE 异步失败终态**（application/sxt/VXLAN/创建子接口失败）；3 INCOMPLETE_FAILURE 同步入口/不完整失败（参数校验、对象不存在）；4 TRANSIENT 处理中瞬时态。
- 旧用例断言期待 processID=3 已过时；异步失败终态是 2。客户端已改：PROCESS_FAILED=2、TERMINAL=(1,2,3)、IN_PROGRESS=(0,4)，测试经常量引用，无需改断言。
- 异步节奏：add 后约 8s retry:1、约 32s retry:2、约 64-80s 落 2。

## 补齐 cpe01 配置（对照 DEV 截图）
- 三个 tag（POST /nodes/tags，报文必须数组，单对象报 ArrayList 反序列化错）：sxt_nni_ip=172.168.213.11、vxlanDstIp=100.94.10.218、vxlanSrcIp=100.149.10.19。
- 两个 smartpath application（fqdn 型、subent 型，同样数组报文）。
- 首次同步报 "Package smart-path is not installed"：根因 options version=null。PUT options 改 version=V2（enableHttpSsl 必须带布尔值，设 false）后同步成功。

## cpe01 设备故障与 rebuild 恢复
- 14:17 起 cpe01 device lost：平台 Started 但 ICMP 不通、控制器连不上；reset、stop/start 均返回 200 且平台态正确，网络始终无响应（VM 内部 eNetOS 未真正可用）。
- 调 ecr-lcm `PUT /vms/{id}/rebuild`（无请求体）彻底重建：底层 vmApiId 由 vm-3109 换为 **vm-3111**，平台侧设备/Node 记录保留。
- 新 VM 回到初始态（默认 SN 005056A44B61、key 未设、ZTP unknown、初始密码 eNetinit@2135 恢复）。复用原 SN/key 重新走 ztp 注册（不新建设备），约 2 分钟回到 enrolled、隧道 Connected；再触发节点同步，配置重新下发，回到 Up/Synchronized。

## 后端串行处理（关键坑）与测试修复
- 并发实验实锤：cu-sdwan 后台 job **串行处理**异步请求，单个失败请求约 80s；同时发两个，第一个 80s 落 2，第二个排队到 171s 才落 2。
- 用例 1 的 add 与用例 7 的 add 仅隔 6s，用例 7 排队导致 wait_terminal 超时（90s/150s 均不够）。
- 修复：用例 1 保存 add_rid；用例 7 开头先 `wait_terminal(add_rid)` 清空串行队列，再删 tag/add；用例 7-9 的 timeout 统一调到 150。
- teardown 期间 mgr 间歇返回非 JSON（JSONDecodeError），已被 _safe 容错，不影响结果。

## 最终结果
- `pytest tests/api/test_sharedbox.py`：**1 passed in 809.75s**，用例 1-18 全 PASS；E2E 用例 19-20 受 SHAREBOX_E2E_ENABLED=False 控制默认不执行。
- 两台节点最终均 Up/Synchronized、bindState=Managed。
- 遗留：3 个历史 status=0 僵尸请求（最早 2024 年），后端不再处理，不占队列。
