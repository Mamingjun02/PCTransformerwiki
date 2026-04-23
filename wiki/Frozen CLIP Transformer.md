Frozen CLIP Transformer 是一篇 2024 年 AAAI 2024 的论文，聚焦把 2D 预训练能力迁移到 3D 点云编码。它的关键做法是冻结 CLIP transformer，只学习 3D token 到视觉语义空间的适配，在当前知识库里最重要的价值是它回答了点云数据少时，能不能借现成大模型这一关键问题，是跨模态路线的代表作。

## 关键信息
- 原始标题：Frozen CLIP Transformer Is an Efficient Point Cloud Encoder
- 年份：2024
- Venue：AAAI 2024
- CCF / 定位：CCF A
- OpenAlex 引用：22
- 标签：2024plus, ccf-a, paper, point-transformer, related, verified-openalex

## 核心看点
- 任务定位：把 2D 预训练能力迁移到 3D 点云编码
- 设计重点：冻结 CLIP transformer，只学习 3D token 到视觉语义空间的适配
- 阅读价值：它回答了点云数据少时，能不能借现成大模型这一关键问题，是跨模态路线的代表作

## 原始笔记提炼
The pretrain-finetune paradigm has achieved great success in NLP and 2D image fields because of the high-quality representation ability and transferability of their pretrained models. However, pretraining such a strong model is difficult in the 3D point cloud field due to the limited amount of point cloud sequences.

## 相关主题
- [[预训练与跨模态]]
- [[Point Transformer 主线]]
- [[Point Transformer 2024+ Top 20]]

## 相关论文
- [[Pix4Point]]：借图像预训练 transformer 增强 3D 点云理解。
- [[Point Transformer V3]]：强调简化、规模化与效率的主线升级版。
- [[PointNAT]]：将邻域聚合与 transformer 结合的大场景分割路线。
- [[PointDifformer]]：融合神经扩散与 transformer 的鲁棒配准方法。

## 来源
- 原始笔记：[2024-frozen-clip-transformer-is-an-efficient-point-cloud-encoder.md](../raw/Papers/Notes/point-transformer-2024plus-top20/2024-frozen-clip-transformer-is-an-efficient-point-cloud-encoder.md)
- PDF：[Papers//PDFs//point-transformer-2024plus-top20//2024-frozen-clip-transformer-is-an-efficient-point-cloud-encoder.pdf](../raw/Papers//PDFs//point-transformer-2024plus-top20//2024-frozen-clip-transformer-is-an-efficient-point-cloud-encoder.pdf)
- OpenAlex：https://openalex.org/W4393149778
- DOI：https://doi.org/10.1609/aaai.v38i3.28013
