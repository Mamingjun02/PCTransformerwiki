---
title: "Frozen CLIP Transformer Is an Efficient Point Cloud Encoder"
authors:
  - "Xiaoshui Huang"
  - "Zhou Huang"
  - "Sheng Li"
  - "Wentao Qu"
  - "Tong He"
  - "Yuenan Hou"
  - "Yifan Zuo"
  - "Wanli Ouyang"
year: 2024
venue: "AAAI 2024"
ccf: "CCF A"
openalex_cited_by: 22
openalex: "https://openalex.org/W4393149778"
doi: "https://doi.org/10.1609/aaai.v38i3.28013"
pdf: "Papers\\PDFs\\point-transformer-2024plus-top20\\2024-frozen-clip-transformer-is-an-efficient-point-cloud-encoder.pdf"
tags:
  - paper
  - point-transformer
  - 2024plus
  - verified-openalex
  - related
  - ccf-a
---

# Frozen CLIP Transformer Is an Efficient Point Cloud Encoder

- 推荐分组：相关
- 真实存在核验：OpenAlex 可检索
- OpenAlex 引用数：22（检索日期 2026-04-09）
- Venue：AAAI 2024
- CCF / 定位：CCF A
- DOI：https://doi.org/10.1609/aaai.v38i3.28013
- OpenAlex：https://openalex.org/W4393149778
- 入选原因：AAAI 2024，点云编码器方向引用已起量。
- PDF：[[Papers/PDFs/point-transformer-2024plus-top20/2024-frozen-clip-transformer-is-an-efficient-point-cloud-encoder.pdf]]
- PDF 来源：https://ojs.aaai.org/index.php/AAAI/article/download/28013/28040

## Abstract

The pretrain-finetune paradigm has achieved great success in NLP and 2D image fields because of the high-quality representation ability and transferability of their pretrained models. However, pretraining such a strong model is difficult in the 3D point cloud field due to the limited amount of point cloud sequences. This paper introduces Efficient Point Cloud Learning (EPCL), an effective and efficient point cloud learner for directly training high-quality point cloud models with a frozen CLIP transformer. Our EPCL connects the 2D and 3D modalities by semantically aligning the image features and point cloud features without paired 2D-3D data. Specifically, the input point cloud is divided into a series of local patches, which are converted to token embeddings by the designed point cloud tokenizer. These token embeddings are concatenated with a task token and fed into the frozen CLIP transformer to learn point cloud representation. The intuition is that the proposed point cloud tokenizer projects the input point cloud into a unified token space that is similar to the 2D images. Comprehensive experiments on 3D detection, semantic segmentation, classification and few-shot learning demonstrate that the CLIP transformer can serve as an efficient point cloud encoder and our method achieves promising performance on both indoor and outdoor benchmarks. In particular, performance gains brought by our EPCL are 19.7 AP50 on ScanNet V2 detection, 4.4 mIoU on S3DIS segmentation and 1.2 mIoU on SemanticKITTI segmentation compared to contemporary pretrained models. Code is available at \url{https://github.com/XiaoshuiHuang/EPCL}.

## Notes

