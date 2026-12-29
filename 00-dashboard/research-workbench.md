---
type: dashboard
updated: 2026-12-28
---
# 研究工作台

> [!note] 2026-12-28 签审结果
> CLM-0801 已替代 CLM-0003。旧值停用。[[09-claims/evidence-review-20261228#四格复核|Sweet Danger 原表对读]] · [[09-claims/evidence-review-20261228|35 条命题复核]] · [[signoff-20261228|25 项读数与 6 条前沿]] · [[deep-semantic-review|52 篇语义复核]]

## 研究入口

| 想回答的问题 | 从这里进入 |
| --- | --- |
| 哪些论文在研究同一件事？ | [[term-index\|术语与论文]] · [[paper-catalog\|369 篇目录]] · [[research-map\|研究地图]] |
| 这句话能引用到什么范围？ | [[proposition-index\|命题索引]] · [[experiment-register\|实验条件与反证]] · [[contradictions\|跨文关系]] |
| 新方法改变了什么？ | [[mechanism-comparisons\|33 组机制对读]] · [[novelty-review\|创新性复核]] |
| 哪些问题还没有答案？ | [[12-research-fronts/index\|前沿]] · [[targeted-review-20261228\|补读选录]] · [[reading-priorities\|章节核查]] |
| 哪些内容已通过核查？ | [[research-capability-audit\|结构检查]] · [[iteration-20261228\|本次验收与边界]] |

## 从问题到实验

六项问题均已签为证据不足。下列条目保留已发表工作的证据边界。

| 前沿 | 科学问题 |
| --- | --- |
| [[12-research-fronts/dataset-shortcuts\|采集平台与类别捷径]] | [[16-research-problems/environment-crossing\|隐藏地址后，包长分类是否仍依赖平台？]] |
| [[12-research-fronts/feature-stability\|判别特征的稳定性]] | [[16-research-problems/feature-invariance\|重组到交互单元能否缓解分段变化？]] |
| [[12-research-fronts/observation-transfer\|观测位置与信息可见性]] | [[16-research-problems/vantage-transfer\|换观测点造成的损失来自样本消失还是信号改变？]] |
| [[12-research-fronts/domain-shift-adaptation\|跨域泛化与概念漂移]] | [[16-research-problems/decision-or-representation\|跨域退化能否只靠调整决策规则恢复？]] |
| [[12-research-fronts/open-world-calibration\|开放世界与低误报检测]] | [[16-research-problems/threshold-transfer\|源域低误报阈值能否跨背景维持？]] |
| [[12-research-fronts/early-decision\|有限观测与早期决策]] | [[16-research-problems/stopping-cost\|提前判断能否在同一误报预算下节约实际等待？]] |

## 数据集与采集谱系

- [[13-datasets/iscx-vpn|ISCX-VPN 2016 的服务、应用和隧道标签]]
- [[13-datasets/iscx-tor|ISCX-Tor 的样本单位与时间窗]]
- [[13-datasets/ustc-tfc|USTC-TFC 2016 的协议组成]]
- [[13-datasets/cstnet-tls13|CSTNET-TLS 1.3 与 TLS-120]]
- [[13-datasets/cira-doh|CIRA-CIC-DoHBrw-2020 的采集平台]]
- [[13-datasets/cse-cic-ids2018|CSE-CIC-IDS2018 与 NetFlow 派生版]]
- [[13-datasets/gtt23|GTT23 的真实出口与转换入口]]
- [[13-datasets/ce450|CE-450×6 的环境留出]]
- [[13-datasets/appsniffer|Appsniffer 与 FlowETC 校园评估]]
- [[13-datasets/nesttor-benchmark|NestTor 的确认集、背景与后采集流]]

## 实验协议

- [[14-evaluation-protocols/split-independence|划分单位、预测单位与样本独立性]]
- [[14-evaluation-protocols/environment-holdout|环境混杂与留出]]
- [[14-evaluation-protocols/vantage-pairing|观测位置与活动配对]]
- [[14-evaluation-protocols/open-world-budget|固定阈值、误报单位与开放世界]]
- [[14-evaluation-protocols/target-access|跨域时允许使用哪些信息]]
- [[14-evaluation-protocols/matched-ablation|消融实验的可归因范围]]
- [[14-evaluation-protocols/cohort-retention|样本过滤、可见性与分母]]
- [[14-evaluation-protocols/prefix-budget|有限前缀与提前决策]]

## 特征与判别依据

- [[15-features/packet-size-direction|包长与方向]]
- [[15-features/timing-rtt|到达间隔与跨层 RTT]]
- [[15-features/burst-adu|Burst、交互结构与应用数据单元]]
- [[15-features/field-visibility|协议字段与身份线索]]
- [[15-features/flow-statistics|流统计与有效观测期]]
- [[15-features/multi-flow-context|多流上下文与活动真值]]
- [[15-features/transform-domain|频域与变换表示]]
- [[15-features/graph-structure|图结构、邻居与跨集合信息]]
- [[15-features/token-coverage|切词与有效字节覆盖]]

## 比较关系图

同一行从原始来源读到可验证的问题。箭头表示分析步骤，不能解释为因果结论。

~~~mermaid
flowchart LR
  A["采集与标签"] --> B["同源样本如何分组"] --> C["类别与环境能否分开"]
  D["观测接口"] --> E["截止时刻可见字段"] --> F["特征增益能否迁移"]
  G["目标域访问"] --> H["模型与阈值各改了什么"] --> I["固定预算下实际误报"]
  C --> J["独立留出与反例"]
  F --> J
  I --> J
~~~
