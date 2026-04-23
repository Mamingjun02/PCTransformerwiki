---
title: "Point Tree Transformer for Point Cloud Registration"
authors:
  - "Meiling Wang"
  - "Guangyan Chen"
  - "Yi Yang"
  - "Li Yuan"
  - "Yufeng Yue"
year: 2025
venue: "IEEE Transactions on Circuits and Systems for Video Technology"
ccf: "CCF B"
openalex_cited_by: 8
openalex: "https://openalex.org/W4406137659"
doi: "https://doi.org/10.1109/tcsvt.2025.3526680"
pdf: ""
tags:
  - paper
  - point-transformer
  - 2024plus
  - verified-openalex
  - core
  - ccf-b
---

# Point Tree Transformer for Point Cloud Registration

- 推荐分组：核心
- 真实存在核验：OpenAlex 可检索
- OpenAlex 引用数：8（检索日期 2026-04-09）
- Venue：IEEE Transactions on Circuits and Systems for Video Technology
- CCF / 定位：CCF B
- DOI：https://doi.org/10.1109/tcsvt.2025.3526680
- OpenAlex：https://openalex.org/W4406137659
- 入选原因：TCSVT 2025，点云配准方向的 Point Tree Transformer。
- PDF：本次未抓到开放 PDF

## Abstract

Point cloud registration is a fundamental task in the fields of computer vision and robotics. Recent advancements in transformer-based methods have demonstrated enhanced performance in this domain. However, the standard attention mechanisms employed in these approaches tend to incorporate numerous points of low relevance, and therefore struggle to focus their attention weights on sparse yet meaningful points. This inefficiency leads to limited local structure modeling capabilities and quadratic computational complexity. To overcome these limitations, we propose the Point Tree Transformer (PTT), a novel transformer-based approach for point cloud registration that efficiently extracts comprehensive local and global features while maintaining linear computational complexity. The PTT constructs hierarchical feature trees from point clouds in a coarse-to-dense manner, and introduces a novel Point Tree Attention (PTA) mechanism. This mechanism adheres to the tree structure to facilitate the progressive convergence of attended regions toward salient points. Specifically, each tree layer selectively identifies a subset of relevant points with the highest attention scores, and subsequent layers focus attention on areas of significant relevance, derived from the child points of the selected point set. The feature extraction process additionally incorporates coarse point features that capture high-level semantic information, thus facilitating local structure modeling and the progressive integration of multiscale information. Consequently, the PTA enables the model to focus on essential local structures and extract intricate local information while maintaining linear computational complexity. Extensive experiments conducted on the 3DMatch, ModelNet40, and KITTI datasets demonstrate that our method outperforms state-of-the-art methods in terms of performance. The code for our method is publicly available at https://github.com/CGuangyan-BIT/PTT.

## Notes

