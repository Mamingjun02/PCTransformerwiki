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
ccf: "国际知名期刊/会议"
openalex_cited_by: 8
openalex: "https://openalex.org/W4410394339"
doi: "https://doi.org/10.26599/cvm.2025.9450388"
pdf: ""
tags:
  - paper
  - point-transformer
  - 2024plus
  - verified-openalex
  - core
  - 国际知名期刊-会议
---

# Point Mask Transformer for Outdoor Point Cloud Semantic Segmentation

- 推荐分组：核心
- 真实存在核验：OpenAlex 可检索
- OpenAlex 引用数：8（检索日期 2026-04-09）
- Venue：Computational Visual Media
- CCF / 定位：国际知名期刊/会议
- DOI：https://doi.org/10.26599/cvm.2025.9450388
- OpenAlex：https://openalex.org/W4410394339
- 入选原因：2025 年较新的 Point Mask Transformer，面向室外点云语义分割。
- PDF：本次未抓到开放 PDF

## Abstract

Current outdoor point-cloud segmentation methods typically formulate semantic segmentation as a per-point/voxel-classification task. Although this strategy is straightforward because it classifies each point directly, it ignores the overall relationship of the category. As an alternative paradigm, mask classification decouples category classification from region localization, allowing the model to better capture overall category relationships. In this paper, we propose a novel approach called the point mask transformer (PMFormer), which transforms the semantic segmentation of point clouds from per-point classification to mask classification using a transformer architecture. The proposed model comprises a 3D backbone, transformer decoder, and segmentation head that predicts a series of binary masks, each associated with a global class label. Furthermore, to accommodate the unique characteristics of large and sparse outdoor point-cloud scenes, we propose three enhancements for the integration of point-cloud data with the transformer: MaskMix, 3D position encoding, and attention weights. We evaluate our model using the SemanticKITTI and nuScenes datasets. Our experimental results show that the proposed method outperforms state-of-the-art semantic segmentation approaches.

## Notes

