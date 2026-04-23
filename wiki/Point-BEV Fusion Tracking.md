Point-BEV Fusion Tracking 是一篇 2024 年 IEEE Transactions on Pattern Analysis and Machine Intelligence 的论文，聚焦3D 点云目标跟踪中的点云与 BEV 融合。它的关键做法是把模板点云、搜索区域和 BEV 表征放进 coarse-to-fine 的 transformer 跟踪框架，在当前知识库里最重要的价值是它展示了 transformer 在时序跟踪场景里的跨表示融合能力，对自动驾驶场景很有参考价值。

## 关键信息
- 原始标题：Exploring Point-BEV Fusion for 3D Point Cloud Object Tracking With Transformer
- 年份：2024
- Venue：IEEE Transactions on Pattern Analysis and Machine Intelligence
- CCF / 定位：CCF A
- OpenAlex 引用：22
- 标签：2024plus, ccf-a, paper, point-transformer, related, verified-openalex

## 核心看点
- 任务定位：3D 点云目标跟踪中的点云与 BEV 融合
- 设计重点：把模板点云、搜索区域和 BEV 表征放进 coarse-to-fine 的 transformer 跟踪框架
- 阅读价值：它展示了 transformer 在时序跟踪场景里的跨表示融合能力，对自动驾驶场景很有参考价值

## 原始笔记提炼
With the prevalent use of LiDAR sensors in autonomous driving, 3D point cloud object tracking has received increasing attention. In a point cloud sequence, 3D object tracking aims to predict the location and orientation of an object in consecutive frames.

## 相关主题
- [[3D 检测与跟踪]]
- [[预训练与跨模态]]
- [[Point Transformer 2024+ Top 20]]

## 相关论文
- [[OneFormer3D]]：统一语义、实例与全景分割的 transformer。
- [[Frozen CLIP Transformer]]：借 frozen CLIP 做 3D 点云编码与迁移的路线。
- [[TULIP]]：面向 LiDAR 上采样的 transformer。
- [[Point-Trajectory Transformer]]：时间序列 3D 检测中的轨迹 transformer。

## 来源
- 原始笔记：[2024-exploring-point-bev-fusion-for-3d-point-cloud-object-tracking-with-transformer.md](../raw/Papers/Notes/point-transformer-2024plus-top20/2024-exploring-point-bev-fusion-for-3d-point-cloud-object-tracking-with-transformer.md)
- OpenAlex：https://openalex.org/W4392450285
- DOI：https://doi.org/10.1109/tpami.2024.3373693
