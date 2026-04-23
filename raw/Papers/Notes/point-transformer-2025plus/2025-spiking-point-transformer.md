---
title: "Spiking Point Transformer for Point Cloud Classification"
authors:
  - "Pan Wu"
  - "Bo Chai"
  - "Hebei Li"
  - "Menghua Zheng"
  - "Yansong Peng"
  - "Zeyu Wang"
  - "Xiaolu Nie"
  - "Yueyi Zhang"
  - "Xiaoyan Sun"
year: 2025
venue: "Proceedings of the AAAI Conference on Artificial Intelligence"
ccf: "A"
openalex_cited_by: 7
openalex: "https://openalex.org/W4409363158"
doi: "https://doi.org/10.1609/aaai.v39i20.35459"
tags:
  - paper
  - point-transformer
  - ccf-a
  - 2025plus
---

# Spiking Point Transformer for Point Cloud Classification

- 推荐级别：高
- 真实存在核验：OpenAlex 可检索
- 影响力参考：OpenAlex `cited_by_count = 7`（检索日期 2026-04-08）
- venue 判断：CCF A
- CCF 依据：你提供的 2022 CCF 目录第 57 页，`AAAI` 为人工智能会议 A 类

## AI 摘要（中文整理）

这篇工作把 `Point Transformer` 路线和 `Spiking Neural Network` 结合起来，目标是做更节能的点云分类。作者提出了面向点云的直接编码方式和新的脉冲神经元设计，让模型在保留有效支撑点的同时降低计算负担。论文的核心卖点不是单纯再做一个分类器，而是证明“脉冲版 Point Transformer”也能在多个真实/合成数据集上做到很强的精度，同时理论能耗明显低于常规 ANN 版本。

## 为什么值得先审

- venue 本身就强：AAAI 2025，CCF A。
- 不是简单套壳，而是明确把 Point Transformer 推到更节能的 SNN 框架里。
- 如果你关心轻量化、边缘部署或低功耗 3D 感知，这篇很值得看。

## 核验链接

- OpenAlex: https://openalex.org/W4409363158
- DOI: https://doi.org/10.1609/aaai.v39i20.35459

