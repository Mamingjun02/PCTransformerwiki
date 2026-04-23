PointCT 是一篇 2024 年 WACV 2024 的论文，聚焦弱监督点云语义分割。它的关键做法是围绕中心点构造 central-based attention，在稀缺标注下增强未标注点表示，在当前知识库里最重要的价值是它说明 Point Transformer 家族并不只追求 fully supervised SOTA，还在往低标注成本方向延展。

## 关键信息
- 原始标题：PointCT: Point Central Transformer Network for Weakly-supervised Point Cloud Semantic Segmentation
- 年份：2024
- Venue：WACV 2024
- CCF / 定位：国际知名期刊/会议
- OpenAlex 引用：16
- 标签：2024plus, core, paper, point-transformer, verified-openalex, 国际知名期刊-会议

## 核心看点
- 任务定位：弱监督点云语义分割
- 设计重点：围绕中心点构造 central-based attention，在稀缺标注下增强未标注点表示
- 阅读价值：它说明 Point Transformer 家族并不只追求 fully supervised SOTA，还在往低标注成本方向延展

## 原始笔记提炼
Although point cloud segmentation has a principal role in 3D understanding, annotating fully large-scale scenes for this task can be costly and time-consuming. To resolve this issue, we propose Point Central Transformer (PointCT), a novel end-to-end trainable transformer network for weakly-supervised point cloud semantic segmentation.

## 相关主题
- [[点云语义分割]]
- [[Point Transformer 主线]]
- [[Point Transformer 2024+ Top 20]]

## 相关论文
- [[PointNAT]]：将邻域聚合与 transformer 结合的大场景分割路线。
- [[3DGTN]]：双重自注意力结合全局与局部特征的分类分割模型。
- [[Point Transformer V3]]：强调简化、规模化与效率的主线升级版。
- [[PointDifformer]]：融合神经扩散与 transformer 的鲁棒配准方法。

## 来源
- 原始笔记：[2024-pointct-point-central-transformer-network-for-weakly-supervised-point-cloud-semantic-segmentation.md](../raw/Papers/Notes/point-transformer-2024plus-top20/2024-pointct-point-central-transformer-network-for-weakly-supervised-point-cloud-semantic-segmentation.md)
- OpenAlex：https://openalex.org/W4394625711
- DOI：https://doi.org/10.1109/wacv57701.2024.00352
