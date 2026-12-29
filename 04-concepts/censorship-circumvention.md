---
type: concept
name: Censorship Circumvention
aliases:
  - 审查规避
  - censorship circumvention
  - internet censorship
  - anti-censorship
tags:
  - censorship-circumvention
  - privacy
  - anonymity
  - Tor
  - encrypted-traffic
  - traffic-analysis
  - tunnel-detection
created: "2026-06-21"
updated: "2026-12-07"
---

# Censorship Circumvention（审查规避）

## 1. 定义

Censorship Circumvention（审查规避）是指绕过国家级互联网审查机制（如中国的 Great Firewall、伊朗的审查系统等）实现自由访问被封锁内容的技术和方法。该领域涵盖三个相互关联的研究方向：

- **审查测量（Censorship Measurement）**：系统性地检测和量化全球互联网审查的范围、方法和影响
- **审查规避工具设计（Circumvention Tool Design）**：设计和实现能抵抗审查检测和封锁的通信协议和工具
- **审查检测与对抗（Censorship Detection & Evasion）**：审查者如何检测规避工具，以及规避者如何抵抗检测

审查规避的核心矛盾在于：审查者控制网络基础设施，拥有比规避者更多的权力和资源（如主动探测、流量分析、IP 封锁等），而规避者需要在不被发现的前提下实现自由通信。

## 2. 核心问题

| 编号 | 问题 | 说明 |
|---|---|---|
| P1 | 可观测性与不可观测性 | 审查规避工具必须在审查者的网络中"不可观测"——不仅内容加密，流量模式也不能暴露工具的存在 |
| P2 | 附带损害（Collateral Damage） | 审查者封锁规避工具时可能误伤正常服务，规避者可利用这一约束设计最大化附带损害的协议 |
| P3 | 主动探测与被动检测 | 审查者既可通过主动探测验证服务身份，也可通过被动流量分析检测规避工具，两种威胁需分别应对 |
| P4 | 协议指纹与行为真实性 | 规避工具的协议特征（如包长度、握手模式）可能形成独特指纹，行为不真实（如浏览模式异常）也会暴露工具身份 |
| P5 | 持续对抗与演化 | 审查机制不断升级（从 IP 封锁到深度包检测到机器学习分类），规避工具也需持续演化 |

## 3. 主要技术路线

### 3.1 审查测量

| 技术路线 | 核心思想 | 优点 | 局限 | 代表论文 |
|---|---|---|---|---|
| 远程测量 (Remote Measurement) | 从全球分布式探测点主动访问被测目标，通过异常检测识别审查行为 | 无需在审查国家部署基础设施；可大规模持续观测 | 探测可能被审查者识别和阻断；无法覆盖所有网络路径 | Censored Planet |
| 被动流量分析 (Passive Traffic Analysis) | 通过分析网络流量的统计特征（包长度、熵、协议指纹）检测规避工具 | 不需主动探测；可在 ISP 级别部署 | 误报率高；需大量标注数据 | How China Detects Shadowsocks |

### 3.2 审查规避工具设计

| 技术路线 | 核心思想 | 优点 | 局限 | 代表论文 |
|---|---|---|---|---|
| 流量混淆 (Traffic Obfuscation) | 通过 padding、随机化、协议伪装等手段改变规避工具的流量特征 | 实现简单；可抵抗基于流量特征的检测 | 无法抵抗基于行为分析的检测；增加带宽开销 | obfs4, Shadowsocks |
| Web 协议隧道 (Web Protocol Tunneling) | 将规避流量伪装为正常的 Web 浏览行为，通过延迟流量替换和用户模拟实现行为真实性 | 流量模式与正常 Web 浏览不可区分；可抵抗行为分析 | 带宽受限于模拟的浏览行为；实现复杂度高 | Huma |
| 未识别协议生成 (Unidentified Protocol Generation) | 自动从真实加密协议的共性特征中采样生成大量结构化加密协议，使封锁必然造成大规模附带损害 | 4.2 x 10^22 种协议变体；性能优于 Obfs4；附带损害保证 | 协议生成器本身需保密；对主动探测仍需额外防御 | UPGen |
| 探测抗性代理 (Probe-resistant Proxy) | 设计能抵抗主动探测的代理服务器，区分合法客户端和审查者探测 | 可抵抗主动探测攻击 | 实现复杂；对新的探测技术需持续更新 | Detecting Probe-resistant Proxies |

### 3.3 审查检测

| 技术路线 | 核心思想 | 优点 | 局限 | 代表论文 |
|---|---|---|---|---|
| 全加密流量检测 | 通过统计规则（popcount 熵、可打印 ASCII 比例等）检测不使用标准协议的全加密流量 | 规则简单高效；可大规模部署 | 规避者可通过协议伪装绕过 | GFW (USENIX 2023) |
| 精确检测 (Precise Detection) | 通过深度学习（CNN、SDAE）和主机级行为分析精确检测审查规避流量 | 在真实网络中验证；支持带拒绝选项的分类 | 需大量标注数据；对新工具泛化能力有限 | Censorship Circumvention Detection (NDSS 2024) |
| 主动探测 (Active Probing) | 通过重放攻击和随机数据探测验证可疑服务的身份 | 可直接验证服务身份；检测精度高 | 可被探测抗性代理防御；需网络控制能力 | How China Detects Shadowsocks |

## 4. 相关方法

- Censored Planet - 互联网规模的纵向审查观测平台
- Great Firewall (GFW) - 中国国家级互联网审查系统
- Shadowsocks - 基于 SOCKS5 的加密代理协议
- obfs4 - Tor 混淆传输协议
- Huma - 基于延迟流量替换的 Web 协议隧道
- UPGen - 未识别协议生成器
- Probe-resistant Proxy - 探测抗性代理

## 5. 相关任务

- Tunnel Detection - 隧道检测
- Traffic Analysis - 流量分析
- Encrypted Traffic Classification - 加密流量分类
- Anonymous Communication - 匿名通信
- Tor Anonymity Network - Tor 匿名网络
- Network Privacy - 网络隐私

## 6. 代表论文

| 论文 | 年份 | 会议 | 核心贡献 | 局限 |
|---|---:|---|---|---|
| Censored Planet | 2020 | CCS | 互联网规模纵向审查观测平台，21.8 亿次测量覆盖 221 个国家 95,000+ 探测点，结合多种远程测量技术 | 探测可能被识别和阻断 |
| How China Detects Shadowsocks | 2020 | IMC | 揭示 GFW 通过被动流量分析（首包长度+Shannon 熵）+ 7 类主动探测（重放+随机）检测 Shadowsocks，探测来自 12,300+ IP | 临时缓解方案易被绕过 |
| Detecting Probe-resistant Proxies | 2020 | NDSS | 系统评估探测抗性代理的安全性，发现通过 TCP 指纹和行为分析可检测 obfs4、Shadowsocks 等代理 | 仅评估现有代理工具 |
| GFW (Fully Encrypted Traffic) | 2023 | USENIX | 逆向分析 GFW 检测全加密流量的规则（popcount 熵、可打印 ASCII 豁免、协议指纹豁免），揭示概率性阻断机制 | 仅分析中国 GFW |
| Censorship Circumvention Detection | 2024 | NDSS | 首次在真实大学校园网络（6000 万流）中精确检测审查规避流量，提出带拒绝选项的分类框架 | 对新工具泛化能力有限 |
| Censorship Evasion (UPGen) | 2025 | USENIX | 自动从 27 种真实协议共性中生成 4.2 x 10^22 种结构化加密协议，使封锁必然造成大规模附带损害 | 协议生成器本身需保密 |
| Huma | 2026 | NDSS | 通过延迟流量替换和显式用户模拟器解决 Web 协议隧道的流量指纹和行为不真实问题，保证审查不可观测性 | 带宽受限于模拟的浏览行为 |
| Pathfinder: Exploring Path Diversity for Assessing Internet Censorship Inconsistency | 2025 | ACSAC | 把探测流量指向不同地理/云平台的服务器即可制造路径多样性：60 周、120 国、144,418 个住宅代理 vantage point 测得 91.7%（110/120）国家存在审查不一致，且云商 peering 决定审查暴露（韩国 AWS 98.93% vs GCP 32.21%），低审查路径可被规避利用 | 既有审查测量在国家层面聚合结论，忽略 ISP 层部署差异；VP 分布偏斜（瑞士/苏丹/赞比亚不足 200 个）且 VPN/住宅代理网络位置偏差，无法控制探测包实际经过的 transit |
| MVPNalyzer: An Investigative Framework for Auditing the Security & Privacy of Mobile VPNs | 2026 | NDSS | 提出三阶段（采集/处理/分析）移动 VPN 冷启动审计框架，无人工交互自动化测量 281 个 Google Play 应用（22 亿+ 安装），揭示 61 个应用产生 10,552 条未加密流、29 个应用存在 DNS/SNI 泄漏、143/281 可被端口/字符串/nDPI 启发式识别、108 个内嵌 OpenVPN 配置仅 1 个合规 | 依赖人工交互脚本而非全自动探索（不使用 Monkey），应用覆盖可能受交互路径限制；可封锁性结论受三种启发式检测能力限制 |
| Iris: Expressive Traffic Analysis for the Modern Internet | 2026 | NSDI | 把多任务流量分析编译化：用户在 Rust 中定义 subscription，编译器跨订阅融合过滤前缀、去重计算、删冗余状态为单条 match-action 流水线，128 个 IP 子网订阅仅 8.2% 吞吐损失、12 核 100 Gbps 零丢包；复刻审查/安全实践测量用例仅 227 行 Rust | 依赖 DPDK 与特定 NIC（Mellanox ConnectX-5），未评估其他硬件；编译时间随订阅规模增长；未在运营商级（400 Gbps）环境验证 |
| Revelio: A Global Study of VoIP Blocking | 2026 | USENIX | 用 STUN 感知扫描（Zstun）+ P1/P2/P3 差分探测远程判定 VoIP 封锁，在 71 国/11 个应用中定位 19 国的 4 类 6 型 STUN 中盒；封锁规则针对协议字段而非流量统计特征（P3 后 WhatsApp 响应 409→275 回升）；阿联酋约 1.5M 个对 vanilla STUN 无响应的 IP 在 P2 下返回伪造 ICMP 不可达 | 无法检出所有 STUN 过滤形态（如仅针对 egress，沙特疑似封 WhatsApp 通话未检出）；远程测量无 ground truth，依赖 P3 反证与境内观测作外部支撑；过滤可观测比例偏低会低估审查强度 |
| PA3: Mitigating Proxy-Induced Traffic Drift in Website Fingerprinting via Model-Agnostic Traffic Tailoring | 2026 | arXiv | 把代理协议差异导致的 WF 特征漂移归因于代理层为加密与协议通信插入的额外字节，用少量可解密探针流量提取三类协议结构指纹（BIH 流大小模式/代理握手序列/BSM 斜率比）并编译成只依赖加密后可观测元数据的裁剪规则，6 个 WF 模型在未见协议上平均 +0.12 F1（相对约 27%，最大单点 +0.411） | 依赖可解密探针流量（受控环境 + 商业代理服务），纯被动场景不适用；仅覆盖 VMess/Shadowsocks/Trojan，未评测 VLess/hy2/ShadowsocksR；假定目标协议已知，对词典外新协议的回退未讨论 |

## 7. 当前共识

1. **审查与规避是持续的军备竞赛**：审查技术从 IP 封锁演进到 DPI 再到 ML 分类，规避工具也从简单加密演进到流量混淆再到行为模拟。
2. **行为真实性是规避工具设计的前沿**：仅加密内容和混淆流量特征已不足够，Huma 等工作表明需要模拟真实的用户浏览行为才能抵抗行为分析。
3. **附带损害是规避者的战略武器**：UPGen 利用"封锁必然误伤正常服务"的约束，自动生成最大化附带损害的协议变体。
4. **被动检测与主动探测相辅相成**：GFW 同时使用被动流量分析（首包特征）和主动探测（重放验证）来检测规避工具，规避者需同时应对两种威胁。
5. **远程测量是理解全球审查格局的关键**：Censored Planet 等平台通过大规模远程测量持续监测全球审查动态。

## 8. 争议与矛盾

1. **隐私与安全的张力**：审查规避技术既服务于言论自由，也可能被用于非法活动。技术本身是中性的，但应用场景涉及伦理争议。
2. **研究公开与安全的平衡**：公开审查机制的逆向分析可能帮助规避者，也可能帮助其他审查国家复制审查技术。
3. **可用性与安全性的权衡**：更安全的规避工具（如行为模拟）通常带宽更低、延迟更高，影响用户体验。

## 9. 对我研究的价值

1. **审查检测技术可借鉴**：GFW 的被动流量分析规则（首包长度、熵检测）和主动探测技术与隧道检测研究直接相关。
2. **行为真实性是新方向**：Huma 的延迟流量替换和用户模拟思想可推广到需要抵抗行为分析的其他场景。
3. **协议生成是通用方法论**：UPGen 的协议参数采样思想可应用于其他需要生成多样化变体的安全场景。
4. **大规模测量方法论**：Censored Planet 的远程测量框架对其他网络测量研究有参考价值。

## 10. 后续问题

- 机器学习驱动的审查检测（如基于深度学习的流量分类）将如何改变审查规避的技术格局？
- QUIC/HTTP3 等新协议的普及是否会影响基于协议指纹的审查检测方法？
- 去中心化审查规避（如 P2P 隧道、域名前置等）能否从根本上解决中心化规避工具的封锁问题？
- 如何评估规避工具在不同审查国家（如中国、伊朗、俄罗斯）的通用性？
- 规避工具的"不可观测性"是否有信息论下界？


## 2026-11-18　新论文证据

| 论文或报告 | 关联与适用条件 |
| --- | --- |
| [[03-paper-notes/2026-S&P-CenRL__A_Framework_for_Performing_Intelligent_Censorship_Measurements\|CenRL]] | 主动测量的采样策略影响可见的审查活动。结果按候选域名、测量预算及观测点给出。 |

## 2026-11-18　深读证据补充

| 新增论文 | 联动点 | 证据口径与可迁移结论 |
| --- | --- | --- |
| [[03-paper-notes/2026-S&P-CenRL__A_Framework_for_Performing_Intelligent_Censorship_Measurements\|CenRL]] | 观察范围与选择策略 | 真实测量中 Top–10K 的自适应选点和仅前 2,000 名的静态对照使用相同测量次数。发现量比较需写清候选域与观测点。 |

## 2026-12-07　新入库论文

- [[03-paper-notes/2026-CCS-Evaluating_Practical_Enumeration_and_Blocking_Attacks_on_the_Snowflake_Circumvention_System|Snowflake 韧性测量]]（CCS 2026）。Snowflake 论文在 2025 年 5–6 月 48 天有界测量中累计观测到超过 21,000 个代理 IP，涉及近 1,000 个 AS。见 PDF 第 1–2、4 页。已核验 `EV-20261207-0710`。
- [[03-paper-notes/2026-CCS-sPAR__(Somewhat)Practical_Anonymous_Router|sPAR]]（CCS 2026）。sPAR Table 5 在当前 TFHE 后端对 20/100 客户端测得每轮 251.7/6087.9 秒，13.1/318.9 秒为换用 GPU 自举算子的投影值。 PDF 第 12 页，§5.1，Table 5。已核验 `EV-20261207-0707`。
