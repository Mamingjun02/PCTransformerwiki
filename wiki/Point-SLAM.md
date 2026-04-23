Point-SLAM 是一篇 2023 年 arXiv (Cornell University) 的论文，聚焦神经点云 SLAM 与 RGB-D 建图。它的关键做法是把神经场特征锚定在可动态生长的点云上，用统一的点表示同时做 tracking 和 mapping，在当前知识库里最重要的价值是它把点云表示、重渲染优化和 SLAM 系统闭环接起来，是本库里最接近点云建图系统化落地的一篇。

## 关键信息
- 原始标题：Point-SLAM: Dense Neural Point Cloud-based SLAM
- 年份：2023
- Venue：arXiv (Cornell University)
- 标签：paper

## 核心看点
- 任务定位：神经点云 SLAM 与 RGB-D 建图
- 设计重点：把神经场特征锚定在可动态生长的点云上，用统一的点表示同时做 tracking 和 mapping
- 阅读价值：它把点云表示、重渲染优化和 SLAM 系统闭环接起来，是本库里最接近点云建图系统化落地的一篇

## 原始笔记提炼
We propose a dense neural simultaneous localization and mapping (SLAM) approach for monocular RGBD input which anchors the features of a neural scene representation in a point cloud that is iteratively generated in an input-dependent data-driven manner. We demonstrate that both tracking and mapping can be performed with the same point-based neural scene representation by minimizing an RGBD-based re-rendering loss.

## 相关主题
- [[SLAM 与神经表示]]
- [[点云配准]]

## 相关论文
- [[PointDifformer]]：融合神经扩散与 transformer 的鲁棒配准方法。
- [[SE3ET]]：面向低重叠配准的 SE(3) 等变 transformer。
- [[Point Tree Transformer]]：层次树注意力加线性复杂度的配准模型。
- [[GridFormer]]：点与网格注意力结合的表面重建模型。

## 来源
- 原始笔记：[2023-point-slam-dense-neural-point-cloud-based-slam.md](../raw/Papers/Notes/2023-point-slam-dense-neural-point-cloud-based-slam.md)
- PDF：[Papers//PDFs//2023-point-slam-dense-neural-point-cloud-based-slam.pdf](../raw/Papers//PDFs//2023-point-slam-dense-neural-point-cloud-based-slam.pdf)
- OpenAlex：https://openalex.org/W4364383465
- DOI：https://doi.org/10.48550/arxiv.2304.04278
