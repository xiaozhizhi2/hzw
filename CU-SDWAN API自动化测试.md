# CU-SDWAN API自动化测试

> **Workspace:** d:\cbc\hzw

---

**User**

`http://internal.cbccom.cn/pages/viewpage.action?pageId=152516032`  这个文档的标题是？

**Assistant**

登录页需要凭据。密码已在 confluence skill 里（Xzz166798.），但用户名被 PII 脱敏，我读不到。

请提供 Confluence 用户名（或确认是否与 Windows 域账号一致），我登录后立即取标题。

---

**User**

我已经登录了

**Assistant**

页面标题：**共享CPE实现**（空间：CTOOffice Docs）

---

**User**

后面需要做CU-SDWAN API自动化测试，测试套件`/d:/cbc/enet-v2-internal-supporting-tools/automate_test/tests/api`写在这个目录下，还需要哪些输入？

**Assistant**

看了现有套件结构（[conftest.py](file:///d:/cbc/enet-v2-internal-supporting-tools/automate_test/conftest.py)、[config.py.test](file:///d:/cbc/enet-v2-internal-supporting-tools/automate_test/config.py.test)、[fixture/api/mgr.py](file:///d:/cbc/enet-v2-internal-supporting-tools/automate_test/fixture/api/mgr.py)、[lib/api/mgr.py](file:///d:/cbc/enet-v2-internal-supporting-tools/automate_test/lib/api/mgr.py)）。现有链路：swagger yaml → j2p.py 生成 lib → fixture → tests。

CU-SDWAN 要开工，缺这些输入：

**1. 接口定义（阻塞）**
- CU-SDWAN 各服务的 OpenAPI/Swagger YAML（含 `$ref` 的 common/definitions 文件），按现有惯例放 `yaml/` 下
- 没有 yaml 就要给接口文档链接（Confluence/在线 swagger 地址），我按文档手写 lib

**2. 环境与鉴权（阻塞）**
- 各服务 base URL：SDWAN 编排/控制器/网关/portal，内外部两套（对应 `*_BASE_URL` / `*_OUT_BASE_URL`）
- 鉴权方式：OIDC 账号密码 / API Key / token 获取接口；是否需要 `permissionArn`、`organizationId` 头
- 测试账号 + 组织 ID（对应 `ORGANIZATION_NAME/ID`）、控制器名、站点/租户 ID

**3. 测试资源（阻塞）**
- 测试设备：类型（CPE/ECR/ECE）、SN、model、fingerprint、是否已 enrolled
- 设备 SSH 信息（IP/端口/账号）用于校验下发结果
- 共享 CPE 场景：是否用你刚给的《共享CPE实现》那套模型，需要几台真实 CPE、资源池（IPAM/ICCID）怎么分配
- 固定配置项：templateId、POP、镜像/deb 包仓库地址

**4. 测试范围（阻塞）**
- 要覆盖的接口清单/功能域（站点、设备入网、隧道、路由策略、NAT/防火墙、监控告警…）
- 每个接口的必测项（正例/边界/错误码），像 `test_node` 那样逐条列，或给需求文档
- 已知后端缺陷、需跳过的用例

**5. 业务规则（影响用例正确性）**
- 配置生效链路：是否有类似 ZTNA 的 `synchronization` 接口，调完要等多久
- 资源删除依赖顺序（防火墙绑定先于策略那类约束）
- 错误码/响应体约定，是否要 `verify_body`

**6. 运行环境**
- 环境名（TEST/QA/DEV）、是否 HTTPS 自签、是否允许创建/删除真实资源或污染共享环境
- 是否复用资源 `IS_REUSE_RESOURCE_API`、报告收件人
- 执行方式：本地 venv + pytest，还是 CI；Python 3.11 是否满足

最少可开工组合：**yaml 或接口文档 + 环境 URL + 账号/组织 ID + 1 台可用 CPE + 用例范围清单**。其余可后补。

你先给哪几项？或者把 Confluence 上的 CU-SDWAN 接口文档链接发我，我先摸清楚再列精确清单。

---

**User**

你好

**Assistant**

你好，继续处理 CU-SDWAN API 自动化测试。

---

**User**

`/d:/cbc/document/project/api-design-2.0/enet-cu-sdwan``/d:/cbc/document/project/v2/design/ESDWAN-8224 共享CPE方案设计/共享CPE配置接口规范-通道 20261103.docx`接口文档参考这些

**Assistant**

已找到 CU-SDWAN 公共和内部 OpenAPI，以及共享 CPE 方案副本。接下来对照 20261103 接口规范的接口定义和已有测试封装，确认测试范围与仍缺环境参数。

收到，这两份文档可以作为 CU-SDWAN API 自动化测试的接口与业务依据，不用再补接口文档。

我确认共享 CPE 测试范围包含开通、关闭、带宽更新、Subnet 更新、结果批量查询，以及 `synservice` / `synPlan` 全量和增量同步；测试还需覆盖重复 VPN、缺少 `sxt_nni_ip`、重复子接口 IP、VPN 不存在等规则。设计稿给出接口字段与业务语义，但当前 OpenAPI YAML 尚未包含新的 `/sdwan/sharedbox/*` 路径，不能直接据此生成全部测试调用。

后续需要补齐的运行输入：

- CU-SDWAN 测试环境 API 地址、鉴权方式及可用测试账号/角色。
- 一台已入网且可测试的共享 CPE：SN、对应 Node，以及已配置 `sxt_nni_ip` 的确认。
- 可用 VPN ID、VLAN、互联 IP、客户 subnet、带宽、网关设备 ID 等隔离测试数据；确认是否允许测试创建和清理配置。
- `synservice` / `synPlan` 的成功样例，以及期望验证的业务场景。现有说明没列出这些接口的完整请求体字段。

另有一个规范差异待确认：新文档路径是 `/sdwan/sharedbox/*`，现有 OpenAPI YAML 里仍是旧 `/api/biz/synservice`、`/api/biz/synPlan`；共享 CPE 专用接口也未出现在 YAML。以 20261103 规范为准的话，我会按新路径和报文实现测试，并将这些 API 暂时手工封装。

---

**User**

0NW5QZWQK61BY，0S5ZXRBMKTXJK
`https://enetxus-oidc-dev.cbccom.cn/platform/setting/vnf-automation-engine/instances`参考这两个虚机创建两个共享cpe自动化测试用的虚机

**Assistant**

登录态未共享；页面跳转到 eNetXus 登录页。我不能代填用户名和密码创建虚机。

请先在已登录的浏览器打开该实例页面，确认登录完成后告诉我；我再读取两个参考虚机配置，并按其规格创建两台共享 CPE 自动化测试虚机。

---

**User**

我已经登录完成了

**Assistant**

Error: Custom model internal error occurred. Please check the proxy response for details.

---

**User**

我已经登录完成了

**Assistant**

Error: Custom model internal error occurred. Please check the proxy response for details.

---

**User**

继续

**User**

继续

**Assistant**

浏览器会话已重置，当前只剩 `about:blank`，登录态和实例页都丢失；未创建虚机。

请重新打开实例页并确认登录，我会继续。之前看到两个参考实例中，`0S5ZXRBMKTXJK` 是已启动的共享 CPE 测试实例；另一个 `0NW5QZWQK61BY` 尚未核实到对应记录。

---

**User**

给我打开登录页啊

**Assistant**

已打开 eNetXus 登录页。请在浏览器完成登录，完成后告诉我；再继续核对参考实例并创建两台测试虚机。

---

**User**

我已经登录了

**Assistant**

Error: Connection timeout (HTTP Status: 500)

---

