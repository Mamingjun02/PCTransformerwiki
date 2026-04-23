Pix4Point 是一篇 2024 年 3DV 2024 的论文，聚焦图像预训练向点云理解的迁移。它的关键做法是通过渐进式点补丁嵌入，把标准视觉 transformer 更平滑地迁移到 3D 点云任务，在当前知识库里最重要的价值是它和 Frozen CLIP Transformer 一起构成本库里最清晰的跨模态预训练分支。

## 关键信息
- 原始标题：Pix4Point: Image Pretrained Standard Transformers for 3D Point Cloud Understanding
- 年份：2024
- Venue：3DV 2024
- CCF / 定位：国际知名期刊/会议
- OpenAlex 引用：14
- 标签：2024plus, paper, point-transformer, related, verified-openalex, 国际知名期刊-会议

## 核心看点
- 任务定位：图像预训练向点云理解的迁移
- 设计重点：通过渐进式点补丁嵌入，把标准视觉 transformer 更平滑地迁移到 3D 点云任务
- 阅读价值：它和 Frozen CLIP Transformer 一起构成本库里最清晰的跨模态预训练分支

## 原始笔记提炼
While Transformers have achieved impressive success in natural language processing and computer vision, their performance on 3D point clouds is relatively poor. This is mainly due to the limitation of Transformers: a demanding need for extensive training data.

## 相关主题
- [[预训练与跨模态]]
- [[Point Transformer 主线]]
- [[Point Transformer 2024+ Top 20]]

## 相关论文
- [[Frozen CLIP Transformer]]：借 frozen CLIP 做 3D 点云编码与迁移的路线。
- [[Point Transformer V3]]：强调简化、规模化与效率的主线升级版。
- [[PointNAT]]：将邻域聚合与 transformer 结合的大场景分割路线。
- [[PointDifformer]]：融合神经扩散与 transformer 的鲁棒配准方法。

## 来源
- 原始笔记：[2024-pix4point-image-pretrained-standard-transformers-for-3d-point-cloud-understanding.md](../raw/Papers/Notes/point-transformer-2024plus-top20/2024-pix4point-image-pretrained-standard-transformers-for-3d-point-cloud-understanding.md)
- OpenAlex：https://openalex.org/W4399563599
- DOI：https://doi.org/10.1109/3dv62453.2024.00113
