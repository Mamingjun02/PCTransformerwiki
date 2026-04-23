---
title: "GEPT-Net: An efficient geometry enhanced point transformer for shield tunnel leakage segmentation"
authors:
  - "Jundi Jiang"
  - "Yueqian Shen"
  - "Jinhu Wang"
  - "Jinguo Wang"
  - "Chenyang Zhang"
  - "Jingyi Wang"
  - "Vagner G. Ferreira"
year: 2025
venue: "ISPRS Journal of Photogrammetry and Remote Sensing"
ccf: ""
openalex_cited_by: 5
openalex: "https://openalex.org/W4407090753"
doi: "https://doi.org/10.1016/j.isprsjprs.2025.01.032"
tags:
  - paper
  - point-transformer
  - 2025plus
  - segmentation
  - international-journal
---

# GEPT-Net: An efficient geometry enhanced point transformer for shield tunnel leakage segmentation

- 推荐级别：高
- 真实存在核验：OpenAlex 可检索
- 影响力参考：OpenAlex `cited_by_count = 5`（检索日期 2026-04-08）
- venue 判断：国际知名期刊
- 备注：`ISPRS Journal of Photogrammetry and Remote Sensing` 没有在我本次从你那份 CCF PDF 中直接抽到 A/B 条目，但它是摄影测量与遥感方向非常强的国际期刊

## AI 摘要（中文整理）

这篇论文把 `Point Transformer` 用到盾构隧道渗漏分割上，但不是简单换 backbone。作者抓住了渗漏通常集中在拼缝和螺栓孔等几何特征明显、强度较低的位置这个先验，在 Point Transformer 里显式融合了 `FPFH` 几何描述子、点云序列化策略和几何增强通道注意力模块。整体目标是在不明显增加计算量的情况下，让模型同时看懂“几何形状”和“强度差异”，从而更准确地定位渗漏区域。论文报告对 leakage 类别取得大约 `85% mIoU` 和 `89% accuracy`，并相对已有 2D/3D 方法有明显提升。

## 为什么值得先审

- 这是“几何先验 + Point Transformer”结合得比较明确的一篇工作。
- 对点云建图、隧道/基础设施场景理解、缺陷检测这类工程方向很有参考价值。
- 如果你关注“如何把结构性先验注入 transformer”，这篇值得细看。

## 核验链接

- OpenAlex: https://openalex.org/W4407090753
- DOI: https://doi.org/10.1016/j.isprsjprs.2025.01.032

