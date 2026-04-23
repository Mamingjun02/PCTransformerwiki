---
title: "DAPoinTr: Domain Adaptive Point Transformer for Point Cloud Completion"
authors:
  - "Yinghui Li"
  - "Qianyu Zhou"
  - "Jingyu Gong"
  - "Ye Zhu"
  - "Richard Dazeley"
  - "Xinkui Zhao"
  - "Xuequan Lu"
year: 2025
venue: "Proceedings of the AAAI Conference on Artificial Intelligence"
ccf: "A"
openalex_cited_by: 1
openalex: "https://openalex.org/W4409367426"
doi: "https://doi.org/10.1609/aaai.v39i5.32537"
tags:
  - paper
  - point-transformer
  - ccf-a
  - 2025plus
  - domain-adaptation
---

# DAPoinTr: Domain Adaptive Point Transformer for Point Cloud Completion

- 推荐级别：高
- 真实存在核验：OpenAlex 可检索
- 影响力参考：OpenAlex `cited_by_count = 1`（检索日期 2026-04-08）
- venue 判断：CCF A
- CCF 依据：你提供的 2022 CCF 目录第 57 页，`AAAI` 为人工智能会议 A 类

## AI 摘要（中文整理）

这篇论文聚焦 `PoinTr / Point Transformer` 在点云补全里的跨域问题。作者发现，只在 CNN backbone 层面对齐特征，对 Transformer 序列特征的域不变性帮助有限，所以提出了一个更完整的域自适应框架：既做全局序列级对齐，也做 token 级局部对齐，再利用多解码器投票一致性来稳住伪标签和目标域预测。整体思路就是把 Point Transformer 从“单域补全器”推进为“可迁移补全器”。

## 为什么值得先审

- venue 强：AAAI 2025，CCF A。
- 主题清晰：不是泛泛 transformer，而是直接围绕 `PoinTr` 做 domain adaptation。
- 如果你后面要处理跨数据集、跨传感器或跨场景的点云补全，这篇会很相关。

## 核验链接

- OpenAlex: https://openalex.org/W4409367426
- DOI: https://doi.org/10.1609/aaai.v39i5.32537

