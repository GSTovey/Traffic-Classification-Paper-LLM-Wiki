---
type: task
name: network-traffic-measurement
created: "2026-11-18"
updated: "2026-12-28"
---

# 网络流量测量

在给定观测点、资源上限和时间窗内，从网络事件估计业务量、链路时延、可达性或遥测指标，再供管理或检测使用。首先确定测量单位、真值、观测分母与决策时可以看到的数据。

| 子任务 | 输入 → 输出 | 对照与指标 | 代表工作 |
|---|---|---|---|
| 流大小估计 | 已有数据面计数 → 流包数 | AAE、重流召回、写入和查询代价 | [[03-paper-notes/2026-TON-Post-Sketch_Machine_Learning_for_Accurate_Flow-Size_Estimation_Across_Sketch_Structures\|PS-ML]] |
| 遥测指标选择 | 包级指标快照 → 逐设备指标子集 | 固定/动态对照、选择比例、下游质量和吞吐 | [[03-paper-notes/2026-TON-SEDMS__Space-Efficient_Dynamic_Metric_Selection_for_Streaming_Telemetry_in_Edge_Networks\|SEDMS]] |
| 查询与编译 | 输入事件、规则和窗口 → 指标流 | 语义一致、状态/寄存器、平台实测 | [[03-paper-notes/2026-FMANO-Toward_Unified_Network_Traffic_Monitoring_Using_SIR\|SIR]] |
| 可达性监测 | 主动连通性观测 → 站点阻断及变化 | 同候选和预算的发现曲线，记录漏覆盖 | [[03-paper-notes/2026-S&P-CenRL__A_Framework_for_Performing_Intelligent_Censorship_Measurements\|CenRL]] |
| 匿名网络性能 | 中继/电路与链路观测 → RTT 分布 | 测量与仿真分别报告，按拓扑及路由条件对照 | [[03-paper-notes/2026-S&P-SaTor__Exploring_Satellite_Routing_in_Tor_to_Reduce_Latency\|SaTor]] |
| 矩阵恢复 | 部分聚合 OD 快照 → 缺失值、预测、异常时段 | 只对缺失位置计算误差，拓扑及时间留出 | [[03-paper-notes/2026-TDSC-Trustworthy_Traffic_Analysis_via_Large_Language_Models\|MPA-LLM]] |

流量分析原型还需计入等待前缀、流表内存、拥塞时的完成率和采样漏失。对同一流的多次评分，应从首次可见事件计时。对存在相关性的流和主体，按时间、采集批次及设备汇总误差。资源核查参考 [[04-concepts/network-telemetry|网络流式遥测]] 和 [[05-methods/streaming-telemetry-sketch|流量遥测的有界摘要]]。

## 2026-11-18　深读证据补充

| 新增论文 | 联动点 | 证据口径与可迁移结论 |
| --- | --- | --- |
| [[03-paper-notes/2026-S&P-CenRL__A_Framework_for_Performing_Intelligent_Censorship_Measurements\|CenRL]] | 主动测量 | 比较调度时固定候选池和预算。目标定义包括发现新阻断、持续阻断和解除阻断。 |
| [[03-paper-notes/2026-FMANO-Toward_Unified_Network_Traffic_Monitoring_Using_SIR\|SIR]] | 窗口化流查询 | 在固定测试流上校验输出及窗口时刻后，再核算状态容量、活跃键和实际设备时延。 |
| [[03-paper-notes/2026-TDSC-Trustworthy_Traffic_Analysis_via_Large_Language_Models\|MPA-LLM]] | 缺失矩阵研究 | 插补的随机缺失和预测的连续未来掩码分别报告，与已存在的 ARI-LLM 使用同掩码对照。 |

## 2026-12-07　新入库论文

- [[03-paper-notes/2026-CCS-Brewing_Under_Pressure__More_Realistic_Tor_Flow_Correlation_Considering_Low_FPRs|ESPRESSO]]（CCS 2026）。ESPRESSO 在 GTTCorr-All 的 ROC 上于候选对 FPR 10⁻⁵ 处报告 TPR 0.660（阈值协议）和 0.880（MLP 协议），该测试入口侧为转换轨迹。 PDF 第 9 页，§7.2，Fig. 7(a)。已核验 `EV-20261207-0709`。
- [[03-paper-notes/2026-CCS-Evaluating_Practical_Enumeration_and_Blocking_Attacks_on_the_Snowflake_Circumvention_System|Snowflake 韧性测量]]（CCS 2026）。Snowflake 论文在 2025 年 5–6 月 48 天有界测量中累计观测到超过 21,000 个代理 IP，涉及近 1,000 个 AS。见 PDF 第 1–2、4 页。已核验 `EV-20261207-0710`。
- [[03-paper-notes/2026-CCS-Large-Scale_Measurement_and_Real-World_Mitigation_of_Web_Browser_Fingerprinting_in_the_Wild|Firefox 指纹防护测量]]（CCS 2026）。按 Firefox 发布遥测和 Fingerprint Pro 模型，Firefox 143 对应防护把截面唯一客户端比例从约 75% 降至 46%。 PDF 第 9 页，§4.2，Fig. 4。已核验 `EV-20261207-0706`。
- [[03-paper-notes/2026-CCS-PhantomChannel__A_Parasitic_Covert_Channel_via_a_Parsing-Boundary_Blind_Spot_in_BLE_Link-Layer_Traffic|PhantomChannel]]（CCS 2026）。PhantomChannel 的观测差异在事先控制底层发射的受控试验中得到评估，表 1 比较发射端实现，表 2 覆盖五个 BLE 对端。 PDF 第 9 页，§6.1–6.2，Tables 1–2。已核验 `EV-20261207-0711`。
- [[03-paper-notes/2026-CCS-Recovering_Process_Variables_from_Industrial_Network_Traffic_via_Search-Based_Optimization|PVParser]]（CCS 2026）。PVParser Table 4 在明文 SWaT/WADI、35 分钟训练窗及 historian 确认规则下，字段 F1 分别为 0.9859 和 0.9630。 PDF 第 11 页，§4.2，Table 4。已核验 `EV-20261207-0712`。
- [[03-paper-notes/2026-CCS-When_Tracking_Learns__Learning-Based_Browser_Fingerprinting_Under_Anti-Fingerprinting_Defenses|LearnedFP]]（CCS 2026）。LearnedFP 在 Fig. 4 的匹配跨期对照及 1,022 设备图库上，以 270 台匹配回访设备报告 Top-1 12.59%，DRAWNAPART 为 4.44%。见 PDF 第 6 页 Fig. 4。已核验 `EV-20261207-0713`。
- [[03-paper-notes/2026-TIFS-IPv6_Address_Correlation_Attacks_on_Encrypted_Traffic_via_Self-Supervised_Contrastive_Learning|6Falcon]]（TIFS 2026）。6Falcon 在 D1 取 100 个标注 IPv6 地址适配、D5 测试时报告地址对 Recall 0.9134、F1 0.9201，真值依赖既有可标注子集。 PDF 第 9–10 页，§VI-A–B，Tables V–VI。已核验 `EV-20261207-0714`。
- [[03-paper-notes/2026-TIFS-OceanWhisper__A_Covert_Communication_Scheme_for_Time-Varying_Underwater_Acoustic_Channels|OceanWhisper]]（TIFS 2026）。OceanWhisper 在 Table III 的 Rayleigh 仿真消融中报告索引认证使替换检测率由 0.503 增为 1.000，替换评价使用 300 次独立试次。 PDF 第 12 页，§V-A，Table III。已核验 `EV-20261207-0708`。

## 观测位置与跨点配对

阅读论文时分开记录作者假设的部署位置、实际抓包接口和最后用于测试的视图。[[03-paper-notes/2026-PAM-A_Measurement_of_Genuine_Tor_Traces_for_Realistic_Website_Fingerprinting|GTT23]] 扩展版附录 B 回顾的 28 个网站指纹数据集中，多数工作用客户端抓包。少数直接记录 Tor cell，客户端、入口与出口记录的含义也不同。这个调查只覆盖网站指纹任务。

- **换点测试。** [[03-paper-notes/2023-S&P-Robust_Multi-tab_Website_Fingerprinting_Attacks_in_the_Wild|ARES]] 图 12 与附录 C 在私有桥端采集并评估。桥端可识别性和同一次访问移动观测点后的变化量是两个问题。
- **同次配对。** [[03-paper-notes/2026-NDSS-CELLSHIFT__RTT-Aware_Trace_Transduction_for_Real-World_Website_Fingerprinting|CELLSHIFT]] §IV-B 表 I 对 31,680 次有效访问记录同一电路的入口与出口。出口序列到真实入口的平均编辑距离为 75.8，变换后为 63.7。该结果来自受控配对，GTT23 的真实用户出口数据没有对应的入口实测。
- **分析哪些变化会抵消。** [[03-paper-notes/2025-NDSS-The_Discriminative_Power_of_Cross-layer_RTTs_in_Fingerprinting_Proxy_Traffic|Cross-layer RTTs]] 图 4 讨论同一路段上两种 RTT 共有的传播时延。服务处理时间或不同的排队经历仍会影响差值。

**配对测量建议。** 同一外层 TCP 连接内按方向比较有效字节范围，记录时钟误差、截断、采样、重传和网卡卸载。跨过终止连接的代理后按独立任务记录配对，报告一对多及无法配对的比例。按任务划分训练与测试，再对同一批测试访问计算两处的分数差、判决翻转和新增误报。保留未完成访问，另报可配对覆盖率。

观测链路示意与案例（本地） · NestTor 跨点实验设想（本地）

## 关联研究问题与对照

[[14-evaluation-protocols/vantage-pairing|观测位置与活动配对]] · [[16-research-problems/vantage-transfer|换观测点造成的损失来自样本消失还是信号改变？]] · [[00-dashboard/research-workbench|研究工作台]]
