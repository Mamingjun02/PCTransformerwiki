---
title: "Point Transformer V3: Simpler, Faster, Stronger"
authors:
  - "Xiaoyang Wu"
  - "Li Jiang"
  - "Peng‐Shuai Wang"
  - "Zhijian Liu"
  - "Xihui Liu"
  - "Yu Qiao"
  - "Wanli Ouyang"
  - "Tong He"
  - "Hengshuang Zhao"
year: 2024
venue: "CVPR 2024"
ccf: "CCF A"
openalex_cited_by: 341
openalex: "https://openalex.org/W4402667891"
doi: "https://doi.org/10.1109/cvpr52733.2024.00463"
pdf: ""
tags:
  - paper
  - point-transformer
  - 2024plus
  - verified-openalex
  - core
  - ccf-a
---

# Point Transformer V3: Simpler, Faster, Stronger

- 推荐分组：核心
- 真实存在核验：OpenAlex 可检索
- OpenAlex 引用数：341（检索日期 2026-04-09）
- Venue：CVPR 2024
- CCF / 定位：CCF A
- DOI：https://doi.org/10.1109/cvpr52733.2024.00463
- OpenAlex：https://openalex.org/W4402667891
- 入选原因：Point Transformer 主线升级版，2024 年影响力最高。
- PDF：本次未抓到开放 PDF

## Abstract

This paper is not motivated to seek innovation within the attention mechanism. Instead, it focuses on overcoming the existing trade-offs between accuracy and efficiency within the context of point cloud processing, leveraging the power of scale. Drawing inspiration from recent advances in 3D large-scale representation learning, we recognize that model performance is more influenced by scale than by intricate design. Therefore, we present Point Transformer V3 (PTv3), which prioritizes simplicity and efficiency over the accuracy of certain mechanisms that are minor to the over-all performance after scaling, such as replacing the precise neighbor search by KNN with an efficient serialized neighbor mapping of point clouds organized with specific patterns. This principle enables significant scaling, expanding the receptive field from 16 to 1024 points while remaining efficient (a 3 x increase in processing speed and a 10 x improvement in memory efficiency compared with its pre-decessor, PTv2). PTv3 attains state-of-the-art results on over 20 downstream tasks that span both indoor and out-door scenarios. Further enhanced with multi-dataset joint training, PTv3 pushes these results to a higher level.

## Notes

