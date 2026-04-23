---
title: "3DGTN: 3-D Dual-Attention GLocal Transformer Network for Point Cloud Classification and Segmentation"
authors:
  - "Dening Lu"
  - "Kyle Gao"
  - "Qian Xie"
  - "Linlin Xu"
  - "Jonathan Li"
year: 2024
venue: "IEEE Transactions on Geoscience and Remote Sensing"
ccf: "国际知名期刊/会议"
openalex_cited_by: 20
openalex: "https://openalex.org/W4395447900"
doi: "https://doi.org/10.1109/tgrs.2024.3393845"
pdf: ""
tags:
  - paper
  - point-transformer
  - 2024plus
  - verified-openalex
  - core
  - 国际知名期刊-会议
---

# 3DGTN: 3-D Dual-Attention GLocal Transformer Network for Point Cloud Classification and Segmentation

- 推荐分组：核心
- 真实存在核验：OpenAlex 可检索
- OpenAlex 引用数：20（检索日期 2026-04-09）
- Venue：IEEE Transactions on Geoscience and Remote Sensing
- CCF / 定位：国际知名期刊/会议
- DOI：https://doi.org/10.1109/tgrs.2024.3393845
- OpenAlex：https://openalex.org/W4395447900
- 入选原因：点云分类与分割双任务的高被引 transformer 网络。
- PDF：本次未抓到开放 PDF

## Abstract

Although the application of Transformers to 3-D point cloud processing has achieved significant progress and success, it is still challenging for existing 3-D Transformer methods to efficiently and accurately learn both valuable global and local features for improved applications. This article presents a novel point cloud representational learning network, called 3-D Dual Self-attention global local (GLocal) Transformer Network (3DGTN), for improved feature learning in both classification and segmentation tasks, with the following key contributions. First, a GLocal feature learning (GFL) block with the dual self-attention mechanism [i.e., a novel point-patch self-attention, called PPSA, and a channel-wise self-attention (CSA)] is designed to efficiently learn the global and local context information. Second, the GFL block is integrated with a multiscale Graph Convolution-based local feature aggregation (LFA) block, leading to a GLocal information extraction module that can efficiently capture critical information. Third, a series of GLocal modules are used to construct a new hierarchical encoder–decoder structure to enable the learning of information in different scales in a hierarchical manner. The proposed framework is evaluated on both classification and segmentation datasets, demonstrating that the proposed method is capable of outperforming many state-of-the-art methods on both synthetic and LiDAR data. Our code has been released at <uri xmlns:mml="http://www.w3.org/1998/Math/MathML" xmlns:xlink="http://www.w3.org/1999/xlink">https://github.com/d62lu/3DGTN</uri>.

## Notes

