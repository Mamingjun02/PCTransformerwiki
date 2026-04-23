---
title: "PReFormer: A memory-efficient transformer for point cloud semantic segmentation"
authors:
  - "Perpetual Hope Akwensi"
  - "Ruisheng Wang"
  - "Bo Guo"
year: 2024
venue: "International Journal of Applied Earth Observation and Geoinformation"
ccf: "国际知名期刊/会议"
openalex_cited_by: 19
openalex: "https://openalex.org/W4391998027"
doi: "https://doi.org/10.1016/j.jag.2024.103730"
pdf: ""
tags:
  - paper
  - point-transformer
  - 2024plus
  - verified-openalex
  - core
  - 国际知名期刊-会议
---

# PReFormer: A memory-efficient transformer for point cloud semantic segmentation

- 推荐分组：核心
- 真实存在核验：OpenAlex 可检索
- OpenAlex 引用数：19（检索日期 2026-04-09）
- Venue：International Journal of Applied Earth Observation and Geoinformation
- CCF / 定位：国际知名期刊/会议
- DOI：https://doi.org/10.1016/j.jag.2024.103730
- OpenAlex：https://openalex.org/W4391998027
- 入选原因：内存友好的点云语义分割 transformer。
- PDF：本次未抓到开放 PDF

## Abstract

The success of transformer networks in the natural language processing and 2D vision domains has encouraged the adaptation of transformers to 3D computer vision tasks. However, most of the existing approaches employ standard backpropagation (SBP). SBP requires the storage of model activations on a forward pass for use during the backward pass, making their memory complexity linearly proportional to model depth, hence, inefficient. Furthermore, most 3D point transformers use the classic QKV matrix multiplication design which comes with a memory bottleneck. To address these issues, we propose a memory-efficient point transformer that makes use of reversible functions and linearized self-attention to minimize SBP and transformer memory complexities, respectively. Additionally, rather than the usual UNet architectural design for segmentation, we adopt a ∇-shaped design to capture multi-size/resolution feature representations towards a finely detailed segmentation. Experimental results on benchmark datasets (Toronto3D, DALES, and CSPC) from different sensor platforms (vehicle, aerial, and backpack) show that our approach uses less than half the number of model parameters compared to its SBP counterpart. It also takes more than twice the input sequence and uses less than half the memory compared to most of the traditional approaches. Additionally, our use of a ∇-shaped architectural design yielded about a 5% increment in model performance over the U-shaped approach. Overall, the proposed PReFormer attained competitive performance compared to the state-of-the-art.

## Notes

