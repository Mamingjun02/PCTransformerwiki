---
title: "GridFormer: Point-Grid Transformer for Surface Reconstruction"
authors:
  - "Shengtao Li"
  - "Ge Gao"
  - "Yudong Liu"
  - "Yu-Shen Liu"
  - "Ming Gu"
year: 2024
venue: "AAAI 2024"
ccf: "CCF A"
openalex_cited_by: 16
openalex: "https://openalex.org/W4393149117"
doi: "https://doi.org/10.1609/aaai.v38i4.28100"
pdf: "Papers\\PDFs\\point-transformer-2024plus-top20\\2024-gridformer-point-grid-transformer-for-surface-reconstruction.pdf"
tags:
  - paper
  - point-transformer
  - 2024plus
  - verified-openalex
  - related
  - ccf-a
---

# GridFormer: Point-Grid Transformer for Surface Reconstruction

- 推荐分组：相关
- 真实存在核验：OpenAlex 可检索
- OpenAlex 引用数：16（检索日期 2026-04-09）
- Venue：AAAI 2024
- CCF / 定位：CCF A
- DOI：https://doi.org/10.1609/aaai.v38i4.28100
- OpenAlex：https://openalex.org/W4393149117
- 入选原因：AAAI 2024，点网格混合 transformer 做表面重建。
- PDF：[[Papers/PDFs/point-transformer-2024plus-top20/2024-gridformer-point-grid-transformer-for-surface-reconstruction.pdf]]
- PDF 来源：https://ojs.aaai.org/index.php/AAAI/article/download/28100/28205

## Abstract

Implicit neural networks have emerged as a crucial technology in 3D surface reconstruction. To reconstruct continuous surfaces from discrete point clouds, encoding the input points into regular grid features (plane or volume) has been commonly employed in existing approaches. However, these methods typically use the grid as an index for uniformly scattering point features. Compared with the irregular point features, the regular grid features may sacrifice some reconstruction details but improve efficiency. To take full advantage of these two types of features, we introduce a novel and high-efficiency attention mechanism between the grid and point features named Point-Grid Transformer (GridFormer). This mechanism treats the grid as a transfer point connecting the space and point cloud. Our method maximizes the spatial expressiveness of grid features and maintains computational efficiency. Furthermore, optimizing predictions over the entire space could potentially result in blurred boundaries. To address this issue, we further propose a boundary optimization strategy incorporating margin binary cross-entropy loss and boundary sampling. This approach enables us to achieve a more precise representation of the object structure. Our experiments validate that our method is effective and outperforms the state-of-the-art approaches under widely used benchmarks by producing more precise geometry reconstructions. The code is available at https://github.com/list17/GridFormer.

## Notes

