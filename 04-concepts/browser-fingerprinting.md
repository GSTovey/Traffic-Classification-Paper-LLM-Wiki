---
type: concept
name: browser-fingerprinting
created: "2026-12-07"
updated: "2026-12-07"
---

# 浏览器设备指纹

## 定义与观察条件

浏览器脚本可见的渲染、设备和配置差异可以用于比较客户端，评价对象通常是浏览器实例、设备或一次访问的会话。[[04-concepts/website-fingerprinting|加密流量网站指纹]]的标签是访问的网站，输入来自网络侧的加密流量行为。

## 两种评价单位

[[03-paper-notes/2026-CCS-Large-Scale_Measurement_and_Real-World_Mitigation_of_Web_Browser_Fingerprinting_in_the_Wild|Firefox 指纹防护测量]] 在约 2500 万 Firefox Release 客户端上按操作系统和指纹模型查看单例比例及群组集中度。PDF 第 9 页 Fig. 4 报告 Firefox 143 对应阶段约 75% 降至 46%。这是同一人群截面的指标。

[[03-paper-notes/2026-CCS-When_Tracking_Learns__Learning-Based_Browser_Fingerprinting_Under_Anti-Fingerprinting_Defenses|LearnedFP]] 按返回设备、时间间隔及图库大小评价重识别。PDF 第 6 页 Fig. 4 在 1,022 设备图库的匹配跨期对照中报告 Top-1 12.59% 对 4.44%。这是给定候选图库的排序结果。

## 防护评估

比较前记录浏览器版本、操作系统、候选人群、可用访问次数、访问间隔和防护组合。去除信号的边际作用通过同人群对照，跨期关联通过授权回访的设备真值和新设备拒绝对照。两项结果可互补，候选证据见 [[09-claims/proposition-index]]。

## 相关入口

- [[04-concepts/website-fingerprinting-defense]]
- [[06-tasks/network-traffic-measurement]]
- [[07-surveys/survey-website-fingerprinting]]
