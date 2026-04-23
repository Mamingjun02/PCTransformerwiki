---
title: "Exploring Point-BEV Fusion for 3D Point Cloud Object Tracking With Transformer"
authors:
  - "Zhipeng Luo"
  - "Changqing Zhou"
  - "Liang Pan"
  - "Gongjie Zhang"
  - "Tianrui Liu"
  - "Yueru Luo"
  - "Haiyu Zhao"
  - "Ziwei Liu"
  - "Shijian Lu"
year: 2024
venue: "IEEE Transactions on Pattern Analysis and Machine Intelligence"
ccf: "CCF A"
openalex_cited_by: 22
openalex: "https://openalex.org/W4392450285"
doi: "https://doi.org/10.1109/tpami.2024.3373693"
pdf: ""
tags:
  - paper
  - point-transformer
  - 2024plus
  - verified-openalex
  - related
  - ccf-a
---

# Exploring Point-BEV Fusion for 3D Point Cloud Object Tracking With Transformer

- 推荐分组：相关
- 真实存在核验：OpenAlex 可检索
- OpenAlex 引用数：22（检索日期 2026-04-09）
- Venue：IEEE Transactions on Pattern Analysis and Machine Intelligence
- CCF / 定位：CCF A
- DOI：https://doi.org/10.1109/tpami.2024.3373693
- OpenAlex：https://openalex.org/W4392450285
- 入选原因：TPAMI 2024，点云目标跟踪中的 transformer 融合方法。
- PDF：本次未抓到开放 PDF

## Abstract

With the prevalent use of LiDAR sensors in autonomous driving, 3D point cloud object tracking has received increasing attention. In a point cloud sequence, 3D object tracking aims to predict the location and orientation of an object in consecutive frames. Motivated by the success of transformers, we propose Point Tracking TRansformer (PTTR), which efficiently predicts high-quality 3D tracking results in a coarse-to-fine manner with the help of transformer operations. PTTR consists of three novel designs. 1) Instead of random sampling, we design Relation-Aware Sampling to preserve relevant points to the given template during subsampling. 2) We propose a Point Relation Transformer for effective feature aggregation and feature matching between the template and search region. 3) Based on the coarse tracking results, we employ a novel Prediction Refinement Module to obtain the final refined prediction through local feature pooling. In addition, motivated by the favorable properties of the Bird's-Eye View (BEV) of point clouds in capturing object motion, we further design a more advanced framework named PTTR++, which incorporates both the point-wise view and BEV representation to exploit their complementary effect in generating high-quality tracking results. PTTR++ substantially boosts the tracking performance on top of PTTR with low computational overhead. Extensive experiments over multiple datasets show that our proposed approaches achieve superior 3D tracking accuracy and efficiency.

## Notes

