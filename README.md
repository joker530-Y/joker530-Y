![Wanyuan Zhang · Java 后端、开源与 AI 应用](./assets/header.svg)

你好，我是 **Wanyuan Zhang**。我用 Java 和 Spring Boot 做后端开发，也做自己用得上的 AI 工具。

我对分布式系统里的**局部故障**特别感兴趣。比如，两个注册中心只有一个可用时，服务还能启动吗？如果一个 Broker 没有返回数据，监控里的「零积压」还可信吗？下面是我为这些问题写的代码和测试。

## 开源贡献

- **[Apache Dubbo #16778](https://github.com/apache/dubbo/pull/16778) · Open**<br>
  隔离单个注册中心的订阅失败，让消费者继续通过可用的注册中心发现服务，并在故障恢复后重试订阅。
- **[Apache RocketMQ #11744](https://github.com/apache/rocketmq/pull/11744) · Draft**<br>
  在消费积压查询中标明结果是否完整，区分「确实为零」和「部分 Broker 未响应」。
- **[Redis Lettuce #4081](https://github.com/redis/lettuce/pull/4081) · Open**<br>
  单独设置连接初始化超时，给 TLS 和 Redis 握手留足时间，同时保留较短的命令超时。

**已合并 · AntV**　我用 AntV G2 的 29 个 PR 做了交互作品[《等一次合并，要多久？》](https://github.com/antvis/GPT-Vis/pull/509)，还为 AVA 编写了[共享单车供需与调度时机示例](https://github.com/antvis/AVA/pull/1182)。

[查看全部公开 PR 和最新进展 →](https://github.com/search?q=author%3Ajoker530-Y+is%3Apr+is%3Apublic&type=pullrequests)

## 代表项目

### [Mall](https://github.com/joker530-Y/Mall-) · 高并发秒杀

基于 [macrozheng/mall](https://github.com/macrozheng/mall) 改造秒杀流程。用 Redis Lua 原子校验限购、拦截重复请求并预扣库存，再通过 RabbitMQ 异步创建订单。

单机 JMeter 测试中，500 个线程共发起 5,000 次请求，初始库存 100 件，最终生成 **100 笔订单**。异步方案的接口响应 P95 为 **15 ms**，包含排队和售罄响应，订单落库时间另计。

[查看压测对照与统计口径](https://github.com/joker530-Y/Mall-/blob/main/document/performance/seckill-phase1c-report.md) · [查看系统架构](https://github.com/joker530-Y/Mall-/blob/main/document/assets/architecture.png)

### [LiveSub](https://github.com/joker530-Y/LiveSub) · 直播双语字幕

在 Chrome 里看外语直播时，Whisper 直接在浏览器中识别音频，优先使用 WebGPU，设备不支持时回退到 WASM。开启翻译后，扩展将识别出的文本发给翻译服务，边接收译文边显示双语字幕。

### [Offer 捕手](https://github.com/joker530-Y/offer-catcher) · 校招岗位匹配

用 Java 解析 PDF 简历，根据技能和求职偏好生成企业官网检索入口。粘贴岗位描述后，可以逐项查看匹配点、技能缺口和简历修改建议。大模型超时或未配置时，规则引擎仍能完成诊断。
