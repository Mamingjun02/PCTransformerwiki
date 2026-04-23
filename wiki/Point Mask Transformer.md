Point Mask Transformer 是一篇 2025 年 Computational Visual Media 的论文，聚焦室外点云语义分割。它的关键做法是把逐点分类改写成 mask classification，并为大规模稀疏户外点云设计专门组件，在当前知识库里最重要的价值是虽然 venue 不是 A/B，但它代表了 Point Transformer 家族吸收 mask-based 统一分割思路的方向。

## 关键信息
- 原始标题：Point Mask Transformer for Outdoor Point Cloud Semantic Segmentation
- 年份：2025
- Venue：Computational Visual Media
- CCF / 定位：国际知名期刊/会议
- OpenAlex 引用：8
- 标签：2024plus, 2025plus, core, paper, point-transformer, supplementary, verified-openalex, 国际知名期刊-会议

## 核心看点
- 任务定位：室外点云语义分割
- 设计重点：把逐点分类改写成 mask classification，并为大规模稀疏户外点云设计专门组件
- 阅读价值：虽然 venue 不是 A/B，但它代表了 Point Transformer 家族吸收 mask-based 统一分割思路的方向

## 原始笔记提炼
Current outdoor point-cloud segmentation methods typically formulate semantic segmentation as a per-point/voxel-classification task. Although this strategy is straightforward because it classifies each point directly, it ignores the overall relationship of the category.

## 相关主题
- [[点云语义分割]]
- [[基础设施与遥感场景]]
- [[Point Transformer 2024+ Top 20]]
- [[Point Transformer 2025+ 筛选]]

## 相关论文
- [[PointNAT]]：将邻域聚合与 transformer 结合的大场景分割路线。
- [[PReFormer]]：以可逆结构和线性注意力降内存的分割模型。
- [[GEPT-Net]]：几何增强 Point Transformer，用于盾构隧道渗漏分割。
- [[3DGTN]]：双重自注意力结合全局与局部特征的分类分割模型。

## 来源
- 原始笔记：[2025-point-mask-transformer-for-outdoor-point-cloud-semantic-segmentation.md](../raw/Papers/Notes/point-transformer-2024plus-top20/2025-point-mask-transformer-for-outdoor-point-cloud-semantic-segmentation.md)
- 原始笔记：[2025-point-mask-transformer.md](../raw/Papers/Notes/point-transformer-2025plus/2025-point-mask-transformer.md)
- OpenAlex：https://openalex.org/W4410394339
- DOI：https://doi.org/10.26599/cvm.2025.9450388
