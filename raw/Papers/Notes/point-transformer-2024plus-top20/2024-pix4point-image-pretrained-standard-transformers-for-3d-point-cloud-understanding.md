---
title: "Pix4Point: Image Pretrained Standard Transformers for 3D Point Cloud Understanding"
authors:
  - "Guocheng Qian"
  - "Abdullah Hamdi"
  - "Xingdi Zhang"
  - "Bernard Ghanem"
year: 2024
venue: "3DV 2024"
ccf: "国际知名期刊/会议"
openalex_cited_by: 14
openalex: "https://openalex.org/W4399563599"
doi: "https://doi.org/10.1109/3dv62453.2024.00113"
pdf: ""
tags:
  - paper
  - point-transformer
  - 2024plus
  - verified-openalex
  - related
  - 国际知名期刊-会议
---

# Pix4Point: Image Pretrained Standard Transformers for 3D Point Cloud Understanding

- 推荐分组：相关
- 真实存在核验：OpenAlex 可检索
- OpenAlex 引用数：14（检索日期 2026-04-09）
- Venue：3DV 2024
- CCF / 定位：国际知名期刊/会议
- DOI：https://doi.org/10.1109/3dv62453.2024.00113
- OpenAlex：https://openalex.org/W4399563599
- 入选原因：3DV 2024，图像预训练迁移到点云 transformer 的代表作。
- PDF：本次未抓到开放 PDF

## Abstract

While Transformers have achieved impressive success in natural language processing and computer vision, their performance on 3D point clouds is relatively poor. This is mainly due to the limitation of Transformers: a demanding need for extensive training data. Unfortunately, in the realm of 3D point clouds, the availability of large datasets is a challenge, exacerbating the issue of training Transformers for 3D tasks. In this work, we solve the data issue of point cloud Transformers from two perspectives: (i) introducing more inductive bias to reduce the dependency of Transformers on data, and (ii) relying on cross-modality pretraining. More specifically, we first present Progressive Point Patch Embedding and present a new point cloud Transformer model namely PViT. PViT shares the same backbone as Transformer but is shown to be less hungry for data, enabling Transformer to achieve performance comparable to the state-of-the-art. Second, we formulate a simple yet effective pipeline dubbed Pix4Point that allows harnessing Transformers pretrained in the image domain to enhance downstream point cloud understanding. This is achieved through a modality-agnostic Transformer backbone with the help of a tokenizer and decoder specialized in the different domains. Pretrained on a large number of widely available images, significant gains of PViT are observed in the tasks of 3D point cloud classification, part segmentation, and semantic segmentation on ScanObjectNN, ShapeNetPart, and S3DIS, respectively. Our code and models are available at https: //github.com/guochengqian/Pix4Point.

## Notes

