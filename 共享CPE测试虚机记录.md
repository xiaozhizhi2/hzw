# CU-SDWAN 共享CPE 自动化测试虚机记录

创建时间：2026-11-11
平台：https://enetxus-oidc-dev.cbccom.cn/platform/setting/vnf-automation-engine/instances
参考实例：`0S5ZXRBMKTXJK`（R-RNDTest-ECR-suntest）、`0NW5QZWQK61BY`（R-RNDTest-ECR-nexus_cu12_15）

## 新建虚机

| 项 | sharedcpe01 | sharedcpegw |
|---|---|---|
| 实例名 | R-RNDTest-ECR-sharedcpe01 | R-RNDTest-ECR-sharedcpegw |
| Device ID（SN） | 0S6M1M1AEXJGA | 0S6N8W23YXJ5N |
| GR device ID | 5808d2ee-d324-4861-ba63-4a1a147282a8 | 83efc74f-1acb-43fb-adc4-4e76b1a2a689 |
| mgr device ID | 90746bde-f9ad-43b7-9b17-a1880beee3cc | 9dcd57c0-762f-4ad7-9675-4ea529cf8263 |
| VNF 实例 ID | 2f453804-49a8-4a7b-bffc-7e3b6dbf4a3b | 待 UI 补（原 5fde9f41 实例已删除） |
| 镜像 | eNetOS-2308-R3P3-test1230 | eNetOS-2308-R3P3-test1126 |
| 规格 | 2Core/2G, 10G | 2Core/2G, 20G |
| eth0 IP | 172.17.12.25/24 GW 172.17.12.1 | 172.17.12.26/24 GW 172.17.12.1 |
| eth0 VLAN | SH406-RND_V81_Internet | SH406-RND_V81_Internet |
| eth1 | 无 | SH406-V207-IEPL |
| MAC | 00:50:56:a4:08:e7 | 待 UI 补（新虚机，MAC 已变） |
| Platform / Site / Cluster | CBC / SH406 / SH406-RND | CBC / SH406 / SH406-RND |
| Customer / Applicant | CU Fabric / automate@test.com | CU Fabric / automate@test.com |
| 入网状态 | **enrolled**（controller defaultCtrl，组织 CU Fabric） | **enrolled**（controller defaultCtrl，组织 CU Fabric） |
| 备注 | 对照 suntest（单网口） | 对照 nexus_cu12_15（双网口，IEPL 用空闲 VLAN 207，IP 留空待远端分配） |

## Node 配置（均已迁到 CU Fabric 下）

| 新 Node | Node ID | 绑定设备 | 参考 Node（只读） | 状态 |
|---|---|---|---|---|
| atest-sharedcpe01 | 01df4d8e-e4c7-4660-96c8-bd04c07ff963（旧 3aecda28 已软删） | 0S6M1M1AEXJGA | cu-sharedCPE（c895db98） | 删重建，eth0/2 application/sxt_nni_ip 已对齐 |
| atest-sharedcpegw | 394cd95a-3ab3-46be-8e93-dd136915b53a | 0S6N8W23YXJ5N | cu-cbgw15（e72a7a24） | 直接改库迁组织，46 biz 对象/3 tag/NBI 全保留，正向 add 仍 110 |

- 迁移方式：cpe01 按用户确认的删重建（解绑→软删旧 Node→设备 Assign CU Fabric→建新 Node 绑设备→克隆 2 application + sxt_nni_ip tag + eth0 管理 IP 172.17.12.25）；cpegw 因含 46 个 biz 对象 + 280 条 NBI，删重建易断引用，改为直接在库内把 node/biz_object/tag 的 organization_id 及设备 assign_to_org_id、owner_id 改到 CU Fabric（3 条 Route cfg_json 内 organizationId 同步改），对象 id 与内部引用全部保留。
- 迁后两台设备 assign_to_org_id=owner_id=CU Fabric；pytest 复跑仍 18 passed/1 skipped（94.74s）。

- atest-sharedcpegw 已建：3 VRF（tableId 40001/40002/40003）、基口 eth0/eth1（5 个历史 VLAN 子接口 eth1.7/14/13/188/2102 已应用户要求删除，现仅 2 物理口）、3 静态路由容器、3 节点防火墙（0BrFWLocalV1/0WanFWLocal/0LanFWLocal）、track 102；模板默认的 SSH_Sec_Policy/WanFWLocalStateV2 及其 eth0 绑定已删除。
- 语义比对：除 eth0 用自身 IP（预期）外，其余本地配置与参考 0 diff。
- 未处理（跨组织依赖）：原参考节点的 11 Connection、11 ConnectionProtocol、6 IPSec、连接生成的 tun 接口、track 101（outgoing 接口由连接生成）。

## 测试节点间连接（automate_test 内）

- 本测试无需创建连接。曾建的 `atest-cpegw-to-cpe01`（id 10190189）已删除，两台节点当前连接数均为 0。

## sharedbox 测试用例（已交付）

- 客户端：`automate_test/lib/api/cu_sdwan_sharedbox.py`（封装 6 端点 + 信封 + 异步 job 推进/轮询）。
- 用例：`automate_test/tests/api/test_sharedbox.py`，共 19 项（18 通过、1 端到端用例默认 skip）。
- 运行：在 `automate_test` 下 `pytest tests/api/test_sharedbox.py -p no:html -v`。
- 实探修正（与 docx 不符，以实现为准）：
  - 真实 context：`http://172.17.9.192:9213/enetxus/cu-sdwan/v2`，端点 `sharedbox/{add,delete,update,resultquery,synservice,synPlan}`；直连无 token，用 Permissionarn/OrganizationId 头。
  - 异步：add/delete/update 落 WAITING 日志即返回，xxl-job 处理；可手动 POST `internal/job/share-box/logs` 推进。
  - processID 真实枚举：0 待处理 / 1 成功 / 2 排队 / 3 失败 / 4 瞬时态（失败是 3，非 docx 的 2）。
  - resultquery 实际含 `boxInfo` 字段（成功为 null）；未知 ID 返回 processID=null、resCode=100。
  - 无 cu_cpe_vpn 记录时，delete/update 同步返回 resCode=101「Share CPE does not exist」。
- 端到端正向用例（含重复 VPN 102、子接口 IP 冲突 104、LAN 冲突 115）由 `config.SHAREBOX_E2E_ENABLED` 控制，默认关闭。

## 正向 add 排查（110，未锁定）

- 现象：正确拓扑（box=cpe01、gwDevID=172.17.12.26）发 add，错误从 113（application 不存在）推进到 110「Failed to update POP side!」（processID=3），证明 gwDevID 已正确解析到 cpegw 并进入 POP 编排；失败后回滚干净，cu_cpe_vpn 无残留。
- 紧轮询实证：共享 CPE 侧子接口短暂建出（约 7.32s 出现、持有约 11s、18.88s 回滚）；POP 侧 cpegw 全程接口恒 7、路由恒 3，零对象变化，失败在 mgr 写之前的解析/校验环节。
- 手工复现：与服务一致的完整子接口报文（数组、wlType=WAN、eth1.3200、Default VRF）POST 被 mgr 接受（201）；回程静态路由（type 小写 static、带 nodeId）也成功。mgr 层写不是瓶颈。
- 已对 cpegw 对齐（均未解决 110）：eth1 基口 cfg/eav（仅 name）/NBI（仅 tagnode）、is_managed=1、VRFDefault、owner_id=automate_test、pop 空对象、device config 置 null、清空网关 tags、软删 eth2/eth3 物理口；candidate 渲染与参考逐字节一致。
- 关键运行态差异：参考设备 running 含 `set vpn ipsec interface eth1`（IPSec/VXLAN underlay 绑定），cpegw running 仅基口 hw-id，无 underlay、无基口 QOS；两测试节点间无任何隧道/连接。
- 已用镜像历史成功入参（vlan 345、custVPNID 222 等）排除数据特异性；cu_gateway_vpn/cu_id_correlation 为输出表，测试节点无记录；mgr 服务内部调用不入 mgr_operation_log。
- 结论：黑盒可查的配置/DB 数据已全部对齐，根因落在服务代码层（疑似 underlay/连接前置校验或网关白名单），无源码/服务日志权限无法进一步定位。

## 待确认

- sharedcpegw 的 VNF 实例 ID 与新 MAC 需登录平台后从 UI 补填。
- sharedcpegw IEPL 口 IP 未填（IEPL 为文本输入，需按线路方分配的互联 IP 补填）。
- 正向 add 依赖 VXLAN/IPSec underlay 预配置（docx 明确为场景预配置），cpegw running 实证缺 `set vpn ipsec interface eth1`；是否先建该预配置（需建连接，与"本测试不建连接"冲突）或接受 110 这一层，需用户拍板。
- config.SHAREBOX_GW_DEV_ID 仍为旧值 172.17.12.15（会改同事 cu-cbgw15），安全值应改 172.17.12.26。
- 用例文件 boxSerNum 仍写 cpegw，与正确角色（boxSerNum=cpe01、gwDevID=172.17.12.26）不一致，启用 E2E 前需调整。
- 两台均已 enrolled 并绑定 defaultCtrl，可开始用例调试。
- 入网后默认账号 enet 的初始密码已失效（平台安全策略轮换），后续 SSH 需用新凭据。
- 后续测试仍需环境参数：CU-SDWAN base URL、鉴权账号/组织ID、VPN ID、VLAN、互联 IP、带宽、网关设备 ID。

## 变更记录

- 2026-11-12：应同事要求两台节点从 automate_test 迁到 CU Fabric。cpe01 删重建（新 Node 01df4d8e）；cpegw 直接改库迁组织（Node 394cd95a 保留，配置零改动）。迁后两设备 assign/owner 均为 CU Fabric，pytest 18 passed/1 skipped 不变。
- 2026-11-11（第二次）：删除 sharedcpe02（Device 0S6MDG8S6XJPT，实例 5fde9f41），按相同参数重建为主机名 sharedcpegw，新 SN 0S6N8W23YXJ5N；两台设备均参照 device_to_enrolled.py 完成入网，状态 enrolled、绑定 defaultCtrl。
- 2026-11-11（第一次）：原 sharedcpe02（Device 0S6M2MHWPXGA0，实例 0f45550e）删除并按相同参数重建。
