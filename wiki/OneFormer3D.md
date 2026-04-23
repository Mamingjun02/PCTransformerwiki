OneFormer3D 是一篇 2024 年 CVPR 2024 的论文，聚焦统一语义、实例和全景分割。它的关键做法是用一组可学习 kernel 和统一 decoder 同时处理实例查询与语义查询，在当前知识库里最重要的价值是它体现了从单任务分割器走向统一分割框架的趋势，适合拉高任务视角。

## 关键信息
- 原始标题：OneFormer3D: One Transformer for Unified Point Cloud Segmentation
- 年份：2024
- Venue：CVPR 2024
- CCF / 定位：CCF A
- OpenAlex 引用：93
- 标签：2024plus, ccf-a, paper, point-transformer, related, verified-openalex

## 核心看点
- 任务定位：统一语义、实例和全景分割
- 设计重点：用一组可学习 kernel 和统一 decoder 同时处理实例查询与语义查询
- 阅读价值：它体现了从单任务分割器走向统一分割框架的趋势，适合拉高任务视角

## 原始笔记提炼
Semantic, instance, and panoptic segmentation of 3D point clouds have been addressed using task-specific models of distinct design. Thereby, the similarity of all seg-mentation tasks and the implicit relationship between them have not been utilized effectively.

## 相关主题
- [[点云语义分割]]
- [[预训练与跨模态]]
- [[Point Transformer 2024+ Top 20]]

## 相关论文
- [[PointNAT]]：将邻域聚合与 transformer 结合的大场景分割路线。
- [[3DGTN]]：双重自注意力结合全局与局部特征的分类分割模型。
- [[PReFormer]]：以可逆结构和线性注意力降内存的分割模型。
- [[PointCT]]：面向弱监督分割的中心注意力路线。

## 来源
- 原始笔记：[2024-oneformer3d-one-transformer-for-unified-point-cloud-segmentation.md](../raw/Papers/Notes/point-transformer-2024plus-top20/2024-oneformer3d-one-transformer-for-unified-point-cloud-segmentation.md)
- OpenAlex：https://openalex.org/W4402727277
- DOI：https://doi.org/10.1109/cvpr52733.2024.01979
