---
title: "Dynamic Cues-Assisted Transformer for Robust Point Cloud Registration"
authors:
  - "Hong Chen"
  - "Pei Yan"
  - "Sihe Xiang"
  - "Yihua Tan"
year: 2024
venue: "CVPR 2024"
ccf: "CCF A"
openalex_cited_by: 13
openalex: "https://openalex.org/W4402774465"
doi: "https://doi.org/10.1109/cvpr52733.2024.02050"
pdf: ""
tags:
  - paper
  - point-transformer
  - 2024plus
  - verified-openalex
  - related
  - ccf-a
---

# Dynamic Cues-Assisted Transformer for Robust Point Cloud Registration

- 推荐分组：相关
- 真实存在核验：OpenAlex 可检索
- OpenAlex 引用数：13（检索日期 2026-04-09）
- Venue：CVPR 2024
- CCF / 定位：CCF A
- DOI：https://doi.org/10.1109/cvpr52733.2024.02050
- OpenAlex：https://openalex.org/W4402774465
- 入选原因：CVPR 2024，点云配准方向高影响力 transformer。
- PDF：本次未抓到开放 PDF

## Abstract

Point Cloud Registration is a critical and challenging task in computer vision. Recent advancements have pre-dominantly embraced a coarse-to-fine matching mechanism, with the key to matching the superpoints located in patches with interframe consistent structures. How-ever, previous methods still face challenges with ambiguous matching, because the interference information aggregated from irrelevant regions may disturb the capture of interframe consistency relations, leading to wrong matches. To address this issue, we propose Dynamic Cues-Assisted Transformer (DCATr). Firstly, the interference from irrelevant regions is greatly reduced by constraining attention to certain cues, i.e., regions with highly correlated structures of potential corresponding superpoints. Secondly, cues-assisted attention is designed to mine the interframe consistency relations, while more attention is assigned to pairs with high consistent confidence in feature aggregation. Finally, a dynamic updating fashion is proposed to facilitate mining richer consistency information, further improving aggregated features' distinctiveness and relieving matching ambiguity. Extensive evaluations on indoor and outdoor standard benchmarks demonstrate that DCATr outperforms all state-of-the-art methods.

## Notes

