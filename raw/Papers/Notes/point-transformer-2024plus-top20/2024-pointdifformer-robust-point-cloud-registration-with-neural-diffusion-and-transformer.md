---
title: "PointDifformer: Robust Point Cloud Registration With Neural Diffusion and Transformer"
authors:
  - "Rui She"
  - "Qiyu Kang"
  - "Sijie Wang"
  - "Wee Peng Tay"
  - "Kai Zhao"
  - "Yang Song"
  - "Tianyu Geng"
  - "Yi Xu"
  - "Diego Navarro Navarro"
  - "Andreas Hartmannsgruber"
year: 2024
venue: "IEEE Transactions on Geoscience and Remote Sensing"
ccf: "国际知名期刊/会议"
openalex_cited_by: 26
openalex: "https://openalex.org/W4390659820"
doi: "https://doi.org/10.1109/tgrs.2024.3351286"
pdf: "Papers\\PDFs\\point-transformer-2024plus-top20\\2024-pointdifformer-robust-point-cloud-registration-with-neural-diffusion-and-transformer.pdf"
tags:
  - paper
  - point-transformer
  - 2024plus
  - verified-openalex
  - core
  - 国际知名期刊-会议
---

# PointDifformer: Robust Point Cloud Registration With Neural Diffusion and Transformer

- 推荐分组：核心
- 真实存在核验：OpenAlex 可检索
- OpenAlex 引用数：26（检索日期 2026-04-09）
- Venue：IEEE Transactions on Geoscience and Remote Sensing
- CCF / 定位：国际知名期刊/会议
- DOI：https://doi.org/10.1109/tgrs.2024.3351286
- OpenAlex：https://openalex.org/W4390659820
- 入选原因：点云配准方向的 PointDifformer。
- PDF：[[Papers/PDFs/point-transformer-2024plus-top20/2024-pointdifformer-robust-point-cloud-registration-with-neural-diffusion-and-transformer.pdf]]
- PDF 来源：https://arxiv.org/pdf/2404.14034

## Abstract

Point cloud registration is a fundamental technique in 3-D computer vision with applications in graphics, autonomous driving, and robotics. However, registration tasks under challenging conditions, under which noise or perturbations are prevalent, can be difficult. We propose a robust point cloud registration approach that leverages graph neural partial differential equations (PDEs) and heat kernel signatures. Our method first uses graph neural PDE modules to extract high-dimensional features from point clouds by aggregating information from the 3-D point neighborhood, thereby enhancing the robustness of the feature representations. Then, we incorporate heat kernel signatures into an attention mechanism to efficiently obtain corresponding keypoints. Finally, a singular value decomposition (SVD) module with learnable weights is used to predict the transformation between two point clouds. Empirical experiments on a 3-D point cloud dataset demonstrate that our approach not only achieves state-of-the-art performance for point cloud registration but also exhibits better robustness to additive noise or 3-D shape perturbations.

## Notes

