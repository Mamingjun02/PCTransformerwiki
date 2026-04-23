---
title: "Point Tree Transformer for Point Cloud Registration"
authors:
  - "Meiling Wang"
  - "Guangyan Chen"
  - "Yi Yang"
  - "Li Yuan"
  - "Yufeng Yue"
year: 2025
venue: "IEEE Transactions on Circuits and Systems for Video Technology"
ccf: "B"
openalex_cited_by: 8
openalex: "https://openalex.org/W4406137659"
doi: "https://doi.org/10.1109/tcsvt.2025.3526680"
tags:
  - paper
  - point-transformer
  - ccf-b
  - 2025plus
  - registration
---

# Point Tree Transformer for Point Cloud Registration

- 推荐级别：高
- 真实存在核验：OpenAlex 可检索
- 影响力参考：OpenAlex `cited_by_count = 8`（检索日期 2026-04-08）
- venue 判断：CCF B
- CCF 依据：你提供的 2022 CCF 目录第 45 页，`TCSVT` 为计算机图形学与多媒体期刊 B 类

## AI 摘要（中文整理）

这篇工作把点云配准里的 transformer 注意力，改造成一种更接近层次树结构的选择机制。作者认为普通自注意力容易把很多低相关点也纳入计算，既浪费算力，也削弱对真正关键局部结构的关注。因此论文提出 `Point Tree Attention`，让模型在粗到细的树状特征结构里逐步收缩注意区域，把注意力集中到更有意义的点和局部结构上，并把复杂度压到线性级别。实验覆盖 3DMatch、ModelNet40 和 KITTI，整体结果优于已有方法。

## 为什么值得先审

- 这是 2025 年后较强的一篇 `Point Transformer` 变体，且已有一定引用。
- 任务是点云配准，和建图、对齐、重定位方向都有交叉。
- “层次树 + 线性复杂度”这个设计点比较值得拆开看。

## 核验链接

- OpenAlex: https://openalex.org/W4406137659
- DOI: https://doi.org/10.1109/tcsvt.2025.3526680

