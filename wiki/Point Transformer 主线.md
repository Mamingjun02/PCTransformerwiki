这条主线关心的已经不只是把 self-attention 用到点云，而是如何在保持几何表达能力的同时，处理规模、效率、场景迁移和任务泛化。

## 优先阅读
- [[Point Transformer V3]]：主线升级的总入口。
- [[PointNAT]]：大场景分割里的主线代表。
- [[Point Tree Transformer]]：把主线带入配准并解决复杂度问题。
- [[DAPoinTr]]：把主线带入跨域补全。
- [[Spiking Point Transformer]]：把主线带向低功耗部署。

## 这批材料呈现出的趋势
- 越来越少的工作执着于更复杂的注意力公式，更多工作开始围绕采样、邻域组织、序列化和复杂度控制。
- 主线论文正在从单一任务 backbone 演化为跨任务组件，分割、配准、补全和部署都能看到 Point Transformer 家族。
- 几何先验没有消失，而是被重新嵌进 transformer 结构里，例如 [[Point Tree Transformer]]、[[SE3ET]] 和 [[GEPT-Net]]。

## 关联页面
- [[Point Transformer 2024+ Top 20]]
- [[Point Transformer 2025+ 筛选]]
- [[高效化与部署]]
- [[研究路线图]]
