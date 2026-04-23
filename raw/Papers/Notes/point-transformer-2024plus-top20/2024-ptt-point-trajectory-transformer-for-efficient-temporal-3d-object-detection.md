---
title: "PTT: Point-Trajectory Transformer for Efficient Temporal 3D Object Detection"
authors:
  - "Kuan‐Chih Huang"
  - "Weijie Lyu"
  - "Ming–Hsuan Yang"
  - "Yi‐Hsuan Tsai"
year: 2024
venue: "CVPR 2024"
ccf: "CCF A"
openalex_cited_by: 14
openalex: "https://openalex.org/W4402715759"
doi: "https://doi.org/10.1109/cvpr52733.2024.01415"
pdf: ""
tags:
  - paper
  - point-transformer
  - 2024plus
  - verified-openalex
  - related
  - ccf-a
---

# PTT: Point-Trajectory Transformer for Efficient Temporal 3D Object Detection

- 推荐分组：相关
- 真实存在核验：OpenAlex 可检索
- OpenAlex 引用数：14（检索日期 2026-04-09）
- Venue：CVPR 2024
- CCF / 定位：CCF A
- DOI：https://doi.org/10.1109/cvpr52733.2024.01415
- OpenAlex：https://openalex.org/W4402715759
- 入选原因：CVPR 2024，时序 3D 检测中的 point trajectory transformer。
- PDF：本次未抓到开放 PDF

## Abstract

Recent temporal LiDAR-based 3D object detectors achieve promising performance based on the two-stage proposal-based approach. They generate 3D box candidates from the first-stage dense detector, followed by different temporal aggregation methods. However, these approaches require per-frame objects or whole point clouds, posing challenges related to memory bank utilization. Moreover, point clouds and trajectory features are combined solely based on concatenation, which may neglect effective interactions between them. In this paper, we propose a point-trajectory transformer with long short-term memory for efficient temporal 3D object detection. To this end, we only utilize point clouds of current-frame objects and their historical trajectories as input to minimize the memory bank storage requirement. Furthermore, we introduce modules to encode trajectory features, focusing on long short-term and future-aware perspectives, and then effectively aggregate them with point cloud features. We conduct extensive experiments on the large-scale Waymo dataset to demon-strate that our approach performs well against state-of-the-art methods. Code and models will be made publicly available at https://github.com/kuanchihhuang/Ptt.

## Notes

