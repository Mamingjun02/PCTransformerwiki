---
title: "CRA-PCN: Point Cloud Completion with Intra- and Inter-level Cross-Resolution Transformers"
authors:
  - "Yi Rong"
  - "Haoran Zhou"
  - "Lixin Yuan"
  - "Mei Cheng"
  - "Jiahao Wang"
  - "Tong Lu"
year: 2024
venue: "AAAI 2024"
ccf: "CCF A"
openalex_cited_by: 15
openalex: "https://openalex.org/W4393154253"
doi: "https://doi.org/10.1609/aaai.v38i5.28268"
pdf: "Papers\\PDFs\\point-transformer-2024plus-top20\\2024-cra-pcn-point-cloud-completion-with-intra--and-inter-level-cross-resolution-transformers.pdf"
tags:
  - paper
  - point-transformer
  - 2024plus
  - verified-openalex
  - related
  - ccf-a
---

# CRA-PCN: Point Cloud Completion with Intra- and Inter-level Cross-Resolution Transformers

- 推荐分组：相关
- 真实存在核验：OpenAlex 可检索
- OpenAlex 引用数：15（检索日期 2026-04-09）
- Venue：AAAI 2024
- CCF / 定位：CCF A
- DOI：https://doi.org/10.1609/aaai.v38i5.28268
- OpenAlex：https://openalex.org/W4393154253
- 入选原因：AAAI 2024，点云补全方向高相关工作。
- PDF：[[Papers/PDFs/point-transformer-2024plus-top20/2024-cra-pcn-point-cloud-completion-with-intra--and-inter-level-cross-resolution-transformers.pdf]]
- PDF 来源：https://ojs.aaai.org/index.php/AAAI/article/download/28268/28527

## Abstract

Point cloud completion is an indispensable task for recovering complete point clouds due to incompleteness caused by occlusion, limited sensor resolution, etc. The family of coarse-to-fine generation architectures has recently exhibited great success in point cloud completion and gradually became mainstream. In this work, we unveil one of the key ingredients behind these methods: meticulously devised feature extraction operations with explicit cross-resolution aggregation. We present Cross-Resolution Transformer that efficiently performs cross-resolution aggregation with local attention mechanisms. With the help of our recursive designs, the proposed operation can capture more scales of features than common aggregation operations, which is beneficial for capturing fine geometric characteristics. While prior methodologies have ventured into various manifestations of inter-level cross-resolution aggregation, the effectiveness of intra-level one and their combination has not been analyzed. With unified designs, Cross-Resolution Transformer can perform intra- or inter-level cross-resolution aggregation by switching inputs. We integrate two forms of Cross-Resolution Transformers into one up-sampling block for point generation, and following the coarse-to-fine manner, we construct CRA-PCN to incrementally predict complete shapes with stacked up-sampling blocks. Extensive experiments demonstrate that our method outperforms state-of-the-art methods by a large margin on several widely used benchmarks. Codes are available at https://github.com/EasyRy/CRA-PCN.

## Notes

