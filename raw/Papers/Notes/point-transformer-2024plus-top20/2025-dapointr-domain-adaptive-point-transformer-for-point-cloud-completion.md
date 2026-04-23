---
title: "DAPoinTr: Domain Adaptive Point Transformer for Point Cloud Completion"
authors:
  - "Yinghui Li"
  - "Qianyu Zhou"
  - "Jingyu Gong"
  - "Ye Zhu"
  - "Richard Dazeley"
  - "Xinkui Zhao"
  - "Xuequan Lu"
year: 2025
venue: "AAAI 2025"
ccf: "CCF A"
openalex_cited_by: 1
openalex: "https://openalex.org/W4409367426"
doi: "https://doi.org/10.1609/aaai.v39i5.32537"
pdf: "Papers\\PDFs\\point-transformer-2024plus-top20\\2025-dapointr-domain-adaptive-point-transformer-for-point-cloud-completion.pdf"
tags:
  - paper
  - point-transformer
  - 2024plus
  - verified-openalex
  - core
  - ccf-a
---

# DAPoinTr: Domain Adaptive Point Transformer for Point Cloud Completion

- 推荐分组：核心
- 真实存在核验：OpenAlex 可检索
- OpenAlex 引用数：1（检索日期 2026-04-09）
- Venue：AAAI 2025
- CCF / 定位：CCF A
- DOI：https://doi.org/10.1609/aaai.v39i5.32537
- OpenAlex：https://openalex.org/W4409367426
- 入选原因：AAAI 2025，点云补全方向的 DAPoinTr。
- PDF：[[Papers/PDFs/point-transformer-2024plus-top20/2025-dapointr-domain-adaptive-point-transformer-for-point-cloud-completion.pdf]]
- PDF 来源：https://ojs.aaai.org/index.php/AAAI/article/download/32537/34692

## Abstract

Point Transformers (PoinTr) have shown great potential in point cloud completion recently. Nevertheless, effective domain adaptation that improves transferability toward target domains remains unexplored. In this paper, we delve into this topic and empirically discover that direct feature alignment on point Transformer’s CNN backbone only brings limited improvements since it cannot guarantee sequence-wise domain-invariant features in the Transformer. To this end, we propose a pioneering Domain Adaptive Point Transformer (DAPoinTr) framework for point cloud completion. DAPoinTr consists of three novel components: Domain Query-based Feature Alignment (DQFA), Point Token-wise Feature alignment (PTFA), and Voted Prediction Consistency (VPC). In particular, DQFA is presented to narrow the global domain gaps from the sequence via the presented domain proxy and domain query at the Transformer encoder and decoder, respectively. PTFA is proposed to close the local domain shifts by aligning the tokens, i.e., point proxy and dynamic query, at the Transformer encoder and decoder, respectively. VPC is designed to consider different Transformer decoders as multiple of experts (MoE) for ensembled prediction voting and pseudo-label generation. Extensive experiments with visualization on several challenging domain adaptation benchmarks demonstrate the effectiveness and superiority of our DAPoinTr compared with other state-of-the-art methods.

## Notes

