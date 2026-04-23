TULIP 是一篇 2024 年 CVPR 2024 的论文，聚焦LiDAR 点云上采样。它的关键做法是在 range image 范式里重设 patch 和 window 几何，使 Swin 式结构更适配 LiDAR 稀疏特性，在当前知识库里最重要的价值是它展示了 transformer 在传感器分辨率增强上的用途，对低线数 LiDAR 场景很实用。

## 关键信息
- 原始标题：TULIP: Transformer for Upsampling of LiDAR Point Clouds
- 年份：2024
- Venue：CVPR 2024
- CCF / 定位：CCF A
- OpenAlex 引用：17
- 标签：2024plus, ccf-a, paper, point-transformer, related, verified-openalex

## 核心看点
- 任务定位：LiDAR 点云上采样
- 设计重点：在 range image 范式里重设 patch 和 window 几何，使 Swin 式结构更适配 LiDAR 稀疏特性
- 阅读价值：它展示了 transformer 在传感器分辨率增强上的用途，对低线数 LiDAR 场景很实用

## 原始笔记提炼
LiDAR Upsampling is a challenging task for the perception systems of robots and autonomous vehicles, due to the sparse and irregular structure of large-scale scene contexts. Recent works propose to solve this problem by converting LiDAR data from 3D Euclidean space into an image super-resolution problem in 2D image space.

## 相关主题
- [[表面重建与上采样]]
- [[3D 检测与跟踪]]
- [[Point Transformer 2024+ Top 20]]

## 相关论文
- [[Point-BEV Fusion Tracking]]：点云与 BEV 融合的 3D 跟踪路线。
- [[GridFormer]]：点与网格注意力结合的表面重建模型。
- [[Point-Trajectory Transformer]]：时间序列 3D 检测中的轨迹 transformer。

## 来源
- 原始笔记：[2024-tulip-transformer-for-upsampling-of-lidar-point-clouds.md](../raw/Papers/Notes/point-transformer-2024plus-top20/2024-tulip-transformer-for-upsampling-of-lidar-point-clouds.md)
- OpenAlex：https://openalex.org/W4402702902
- DOI：https://doi.org/10.1109/cvpr52733.2024.01454
