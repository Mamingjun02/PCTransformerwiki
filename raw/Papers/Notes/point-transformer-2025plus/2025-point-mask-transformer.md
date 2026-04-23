---
title: "Point Mask Transformer for Outdoor Point Cloud Semantic Segmentation"
authors:
  - "Xiangqian Li"
  - "Xin Tan"
  - "Zhizhong Zhang"
  - "Yuan Xie"
  - "Lizhuang Ma"
year: 2025
venue: "Computational Visual Media"
ccf: "C"
openalex_cited_by: 8
openalex: "https://openalex.org/W4410394339"
doi: "https://doi.org/10.26599/cvm.2025.9450388"
tags:
  - paper
  - point-transformer
  - 2025plus
  - supplementary
---

# Point Mask Transformer for Outdoor Point Cloud Semantic Segmentation

- 推荐级别：补充
- 真实存在核验：OpenAlex 可检索
- 影响力参考：OpenAlex `cited_by_count = 8`（检索日期 2026-04-08）
- venue 判断：CCF C / 补充保留
- CCF 依据：你提供的 2022 CCF 目录第 46 页，`CVMJ / Computational Visual Media` 为 C 类

## AI 摘要（中文整理）

这篇论文把室外点云语义分割从传统的逐点分类范式，改写成更接近 `mask classification` 的 transformer 范式。作者认为，逐点分类虽然直接，但难以建模整体类别与区域之间的关系，因此提出 `PMFormer`，把类别判断和区域定位解耦，并额外设计了适配大规模稀疏户外点云的几个组件，比如 `MaskMix`、3D 位置编码和专门的注意力权重设计。实验在 `SemanticKITTI` 和 `nuScenes` 上优于已有方法。

## 为什么我还保留它

- 它不是 CCF A/B，而是 CCF C，所以我把它放在补充阅读。
- 但它与 `Point Transformer` 主题很贴，且 2025 年后已有一定引用。
- 如果你后面想看“point transformer 家族如何吸收 mask classification 思路”，这篇可以当补充样本。

## 核验链接

- OpenAlex: https://openalex.org/W4410394339
- DOI: https://doi.org/10.26599/cvm.2025.9450388

