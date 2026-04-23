---
title: "OneFormer3D: One Transformer for Unified Point Cloud Segmentation"
authors:
  - "Maxim Kolodiazhnyi"
  - "Anna Vorontsova"
  - "Anton Konushin"
  - "Д. И. Рухович"
year: 2024
venue: "CVPR 2024"
ccf: "CCF A"
openalex_cited_by: 93
openalex: "https://openalex.org/W4402727277"
doi: "https://doi.org/10.1109/cvpr52733.2024.01979"
pdf: ""
tags:
  - paper
  - point-transformer
  - 2024plus
  - verified-openalex
  - related
  - ccf-a
---

# OneFormer3D: One Transformer for Unified Point Cloud Segmentation

- 推荐分组：相关
- 真实存在核验：OpenAlex 可检索
- OpenAlex 引用数：93（检索日期 2026-04-09）
- Venue：CVPR 2024
- CCF / 定位：CCF A
- DOI：https://doi.org/10.1109/cvpr52733.2024.01979
- OpenAlex：https://openalex.org/W4402727277
- 入选原因：CVPR 2024 高影响力统一点云分割 transformer。
- PDF：本次未抓到开放 PDF

## Abstract

Semantic, instance, and panoptic segmentation of 3D point clouds have been addressed using task-specific models of distinct design. Thereby, the similarity of all seg-mentation tasks and the implicit relationship between them have not been utilized effectively. This paper presents a unified, simple, and effective model addressing all these tasks jointly. The model, named OneFormer3D, performs instance and semantic segmentation consistently, using a group of learnable kernels, where each kernel is responsible for generating a mask for either an instance or a semantic category. These kernels are trained with a transformer-based decoder with unified instance and semantic queries passed as an input. Such a design enables training a model end-to-end in a single run, so that it achieves top performance on all three segmentation tasks simultaneously. Specifically, our OneFormer3D ranks 1<sup xmlns:mml="http://www.w3.org/1998/Math/MathML" xmlns:xlink="http://www.w3.org/1999/xlink">st</sup> and sets a new state-of-the-art (+2.1 mAP<inf xmlns:mml="http://www.w3.org/1998/Math/MathML" xmlns:xlink="http://www.w3.org/1999/xlink">50</inf>) in the ScanNet test leader-board. We also demonstrate the state-of-the-art results in semantic, instance, and panoptic segmentation of ScanNet (+21 PQ), ScanNet200 (+3.8 mAP<inf xmlns:mml="http://www.w3.org/1998/Math/MathML" xmlns:xlink="http://www.w3.org/1999/xlink">50</inf>), and S3DIS (+0.8 mIoU) datasets.

## Notes

