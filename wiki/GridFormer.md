GridFormer 是一篇 2024 年 AAAI 2024 的论文，聚焦离散点云到连续表面的重建。它的关键做法是通过点特征和规则网格特征之间的 point-grid transformer 同时保留细节和效率，在当前知识库里最重要的价值是它连接了点云 transformer 与隐式重建问题，适合补足几何建模视角。

## 关键信息
- 原始标题：GridFormer: Point-Grid Transformer for Surface Reconstruction
- 年份：2024
- Venue：AAAI 2024
- CCF / 定位：CCF A
- OpenAlex 引用：16
- 标签：2024plus, ccf-a, paper, point-transformer, related, verified-openalex

## 核心看点
- 任务定位：离散点云到连续表面的重建
- 设计重点：通过点特征和规则网格特征之间的 point-grid transformer 同时保留细节和效率
- 阅读价值：它连接了点云 transformer 与隐式重建问题，适合补足几何建模视角

## 原始笔记提炼
Implicit neural networks have emerged as a crucial technology in 3D surface reconstruction. To reconstruct continuous surfaces from discrete point clouds, encoding the input points into regular grid features (plane or volume) has been commonly employed in existing approaches.

## 相关主题
- [[表面重建与上采样]]
- [[SLAM 与神经表示]]
- [[Point Transformer 2024+ Top 20]]

## 相关论文
- [[TULIP]]：面向 LiDAR 上采样的 transformer。
- [[Point-SLAM]]：用神经点云表示同时做跟踪与建图的 SLAM 工作。
- [[Instant-NGP]]：多分辨率哈希编码的高效神经表示基石。

## 来源
- 原始笔记：[2024-gridformer-point-grid-transformer-for-surface-reconstruction.md](../raw/Papers/Notes/point-transformer-2024plus-top20/2024-gridformer-point-grid-transformer-for-surface-reconstruction.md)
- PDF：[Papers//PDFs//point-transformer-2024plus-top20//2024-gridformer-point-grid-transformer-for-surface-reconstruction.pdf](../raw/Papers//PDFs//point-transformer-2024plus-top20//2024-gridformer-point-grid-transformer-for-surface-reconstruction.pdf)
- OpenAlex：https://openalex.org/W4393149117
- DOI：https://doi.org/10.1609/aaai.v38i4.28100
