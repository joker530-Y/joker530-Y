你好，我叫张万远。

## 开源贡献

<!-- PR_LIST:START -->
### 已合并（Merged · 9）

- **[Apache Dubbo #16774](https://github.com/apache/dubbo/pull/16774)** · `2026-12-22` · `Java / RPC`<br>
  为 Triple HTTP/2 协议补齐只读模式（advisory GOAWAY）行为验证测试，确保服务端进入只读态时不会提前触发完整关闭握手，直到显式 close。
- **[AntV AVA #1205](https://github.com/antvis/AVA/pull/1205)** · `2026-12-24` · `DuckDB / TypeScript`<br>
  新增 Sentry Cloud 只读 DuckDB 数据源适配器（+1,156/-1），支持按事件次数与受影响用户数双维度排查线上异常。
- **[AntV AVA #1182](https://github.com/antvis/AVA/pull/1182)** · `2026-12-22` · `示例与文档`<br>
  编写共享单车供需与调度时机分析示例。
- **[AntV G2Plot #3966](https://github.com/antvis/G2Plot/pull/3966)** · `2026-12-28`<br>
  feat(v3): add partition chart component (#3893)
- **[AntV G2Plot #3959](https://github.com/antvis/G2Plot/pull/3959)** · `2026-12-23` · `工程分析场景`<br>
  新增路由级 JS 产物体积诊断分析场景，对比拆分 vendor chunk 后各路由首屏加载变化。
- **[AntV G2Plot #3951](https://github.com/antvis/G2Plot/pull/3951)** · `2026-12-22` · `工程分析场景`<br>
  新增 CI 重跑耗时排查复合分析场景，区分追加机器分钟最多与最需优先排查的失败任务。
- **[AntV GPT-Vis #509](https://github.com/antvis/GPT-Vis/pull/509)** · `2026-12-18` · `数据可视化`<br>
  基于 AntV G2 的 29 个 PR 数据制作交互作品《等一次合并，要多久？》。
- **[agentic-os-org/ANOLISA #18183](https://github.com/agentic-os-org/ANOLISA/pull/18183)** · `2026-12-29`<br>
  fix(skill): reject duplicate keys in json_get
- **[apache/paimon #12289](https://github.com/apache/paimon/pull/12289)** · `2026-12-28`<br>
  [format] Write TIMESTAMP_LTZ values in UTC in JSON files

### 审核中（In Review · 9）

- **[Apache Dubbo #16781](https://github.com/apache/dubbo/pull/16781)** · `Open` · `Java / 多注册中心`<br>
  多注册中心场景下隔离单个注册中心的 Provider 注册与元数据刷新异常，避免波及健康注册中心，并修复恢复后 Dubbo 与 Nacos 状态不一致问题。
- **[Apache Dubbo #16785](https://github.com/apache/dubbo/pull/16785)** · `Open` · `Java / 优雅停机`<br>
  为元数据上报关闭路径增加重试调度守卫，避免停机阶段的延迟写入失败引发二次异常。
- **[Apache Dubbo #16778](https://github.com/apache/dubbo/pull/16778)** · `Open` · `Java / 服务发现`<br>
  双 Nacos 注册中心且 `registry.check=false` 时隔离失败的服务发现订阅，让消费者继续通过健康注册中心启动，并在故障恢复后自动重试。
- **[Redis Lettuce #4081](https://github.com/redis/lettuce/pull/4081)** · `Open` · `Java / Redis 客户端`<br>
  新增 `ClientOptions.Builder.connectionInitializationTimeout(Duration)`，独立配置连接初始化超时，兼顾 TLS / Redis 握手与较短的命令超时。
- **[MySQL Server #958](https://github.com/mysql/mysql-server/pull/958)** · `Open` · `MySQL / 复制`<br>
  唯一键变更场景下按事件顺序应用 Update_rows，避免主从复制回放冲突。
- **[apache/pulsar #29919](https://github.com/apache/pulsar/pull/29919)** · `Open`<br>
  [fix][client] Skip stale epoch messages in zero-queue listener callbacks
- **[apache/pulsar #29409](https://github.com/apache/pulsar/pull/29409)** · `Open`<br>
  [fix][client] Prevent stale epoch messages from completing pending receiveAsync requests after redelivery
- **[reactor/reactor-core #4571](https://github.com/reactor/reactor-core/pull/4571)** · `Open`<br>
  Fix ParallelFlux.ordered() hanging when a rail fails
- **[Apache RocketMQ #11744](https://github.com/apache/rocketmq/pull/11744)**（配套 [rocketmq-apis #118](https://github.com/apache/rocketmq-apis/pull/118)） · `Draft` · `Java / 消息队列`<br>
  在消费积压查询响应中显式返回结果完整性标记，区分「真实零积压」与「部分 Broker 未响应」。
<!-- PR_LIST:END -->

[查看全部公开 PR 与最新评审进展 →](https://github.com/search?q=author%3Ajoker530-Y+is%3Apr+is%3Apublic&type=pullrequests)

---

## 代表项目

### [Mall](https://github.com/joker530-Y/Mall-) · 高并发秒杀与电商链路改造
`Java` · `Spring Boot 3` · `MySQL` · `Redis Lua` · `RabbitMQ` · `Caffeine` · `Vue 3`

基于 [macrozheng/mall](https://github.com/macrozheng/mall) 重构秒杀核心链路：使用 Redis Lua 脚本原子完成限购、防重与库存预扣，通过 RabbitMQ 异步削峰落库；并补齐 `X-Request-Id` 下单幂等、支付幂等、对象归属校验与 Redis + Caffeine 两级缓存。

单机 JMeter 压测（500 线程 × 10 轮，共 5,000 次请求，初始库存 100 件）：同步 DB 基线 P95 **929 ms**（Avg 442.1 ms）降至异步方案接口 P95 **15 ms**（Avg 6.75 ms，P99 28 ms），最终 DB 成交 **100 笔**、`oversold = 0`、`duplicateOrder = 0`（接口延迟包含排队与售罄快速响应，订单落库时间另计）。

[查看压测对照与统计口径](https://github.com/joker530-Y/Mall-/blob/main/document/performance/seckill-phase1c-report.md) · [查看系统架构图](https://github.com/joker530-Y/Mall-/blob/main/document/assets/architecture.png)

### [Offer 捕手](https://github.com/joker530-Y/offer-catcher) · 校招岗位匹配与简历诊断
`Java` · `PDF 解析` · `规则引擎` · `LLM 增强与降级` · `Docker`

纯 Java 实现的校招求职匹配与诊断工具：解析 PDF 简历生成画像，接入 12 家企业招聘官网适配器生成动态检索入口，并对照目标岗位 JD 输出匹配点、技能缺口与简历修改建议。采用**规则引擎打底 + 可选大模型增强**架构，大模型超时或未配置时仍可稳定完成诊断。

### [VivaLab](https://github.com/joker530-Y/VivaLab) · 基于 Java 源码的后端模拟面试插件
`Java 21` · `Node.js` · `OpenCode Plugin` · `AI 工作流`

扫描本地 Java 工程的类与方法结构，直接围绕真实业务代码展开架构决策追问、边界条件拷打、当场复盘与专项强化练习。

### [LiveSub](https://github.com/joker530-Y/LiveSub) · 浏览器端侧 WebGPU 直播双语字幕扩展
`Chrome MV3` · `Whisper WebGPU / WASM` · `流式翻译`

无需本地后端服务，直接在浏览器中捕获标签页音频并运行 Whisper 语音识别（优先 WebGPU，不支持时自动回退 WASM），结合流式翻译边识别边叠加双语字幕。
