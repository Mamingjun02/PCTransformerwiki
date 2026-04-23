---
title: "TULIP: Transformer for Upsampling of LiDAR Point Clouds"
authors:
  - "Bin Yang"
  - "Patrick Pfreundschuh"
  - "Roland Siegwart"
  - "Marco Hutter"
  - "Peyman Moghadam"
  - "Vaishakh Patil"
year: 2024
venue: "CVPR 2024"
ccf: "CCF A"
openalex_cited_by: 17
openalex: "https://openalex.org/W4402702902"
doi: "https://doi.org/10.1109/cvpr52733.2024.01454"
pdf: ""
tags:
  - paper
  - point-transformer
  - 2024plus
  - verified-openalex
  - related
  - ccf-a
---

# TULIP: Transformer for Upsampling of LiDAR Point Clouds

- 推荐分组：相关
- 真实存在核验：OpenAlex 可检索
- OpenAlex 引用数：17（检索日期 2026-04-09）
- Venue：CVPR 2024
- CCF / 定位：CCF A
- DOI：https://doi.org/10.1109/cvpr52733.2024.01454
- OpenAlex：https://openalex.org/W4402702902
- 入选原因：CVPR 2024，LiDAR 点云上采样方向代表作。
- PDF：本次未抓到开放 PDF

## Abstract

LiDAR Upsampling is a challenging task for the perception systems of robots and autonomous vehicles, due to the sparse and irregular structure of large-scale scene contexts. Recent works propose to solve this problem by converting LiDAR data from 3D Euclidean space into an image super-resolution problem in 2D image space. Although their methods can generate high-resolution range images with fine-grained details, the resulting 3D point clouds often blur out details and predict invalid points. In this paper, we propose TULIP, a new method to reconstruct high-resolution LiDAR point clouds from low-resolution LiDAR input. We also follow a range image-based approach but specifically modify the patch and window geometries of a Swin- Transformer-based network to better fit the characteristics of range images. We conducted several experiments on three public real-world and simulated datasets. TULIP outperforms state-of-the-art methods in all relevant metrics and generates robust and more realistic point clouds than prior works. The code is available at https://github.com/ethz-asl/TULIP.git.

## Notes

