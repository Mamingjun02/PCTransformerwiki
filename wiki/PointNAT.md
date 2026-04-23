PointNAT 是一篇 2024 年 IEEE Transactions on Geoscience and Remote Sensing 的论文，聚焦大规模场景点云语义分割。它的关键做法是把邻域聚合和 transformer 一起设计，而不是把局部和全局两套模块松散拼接，在当前知识库里最重要的价值是它是把 Point Transformer 主线推向大场景分割的代表样本，尤其适合遥感与室外场景阅读。

## 关键信息
- 原始标题：PointNAT: Large-Scale Point Cloud Semantic Segmentation via Neighbor Aggregation With Transformer
- 年份：2024
- Venue：IEEE Transactions on Geoscience and Remote Sensing
- CCF / 定位：国际知名期刊/会议
- OpenAlex 引用：26
- 标签：2024plus, core, paper, point-transformer, verified-openalex, 国际知名期刊-会议

## 核心看点
- 任务定位：大规模场景点云语义分割
- 设计重点：把邻域聚合和 transformer 一起设计，而不是把局部和全局两套模块松散拼接
- 阅读价值：它是把 Point Transformer 主线推向大场景分割的代表样本，尤其适合遥感与室外场景阅读

## 原始笔记提炼
Given the prominence of 3D sensors in recent years, 3D point clouds are worthy to be further investigated for environment perception and scene understanding. Learning accurate local and global contexts in point clouds is pivotal for semantic segmentation, and neighbor aggregation and Transformers have achieved notable success in local and global perception in point cloud analysis, respectively.

## 相关主题
- [[Point Transformer 主线]]
- [[点云语义分割]]
- [[基础设施与遥感场景]]
- [[Point Transformer 2024+ Top 20]]

## 相关论文
- [[3DGTN]]：双重自注意力结合全局与局部特征的分类分割模型。
- [[PReFormer]]：以可逆结构和线性注意力降内存的分割模型。
- [[PointCT]]：面向弱监督分割的中心注意力路线。
- [[GEPT-Net]]：几何增强 Point Transformer，用于盾构隧道渗漏分割。

## 来源
- 原始笔记：[2024-pointnat-large-scale-point-cloud-semantic-segmentation-via-neighbor-aggregation-with-transformer.md](../raw/Papers/Notes/point-transformer-2024plus-top20/2024-pointnat-large-scale-point-cloud-semantic-segmentation-via-neighbor-aggregation-with-transformer.md)
- OpenAlex：https://openalex.org/W4399206244
- DOI：https://doi.org/10.1109/tgrs.2024.3407761
