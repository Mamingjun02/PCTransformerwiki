SE3ET 是一篇 2024 年 IEEE Robotics and Automation Letters 的论文，聚焦低重叠点云配准。它的关键做法是把 SE(3) 等变卷积和等变 transformer 放到同一框架里，提升大位姿误差下的鲁棒性，在当前知识库里最重要的价值是它体现了几何对称性先验如何和 transformer 结合，特别适合机器人配准场景。

## 关键信息
- 原始标题：SE3ET: SE(3)-Equivariant Transformer for Low-Overlap Point Cloud Registration
- 年份：2024
- Venue：IEEE Robotics and Automation Letters
- CCF / 定位：国际知名期刊/会议
- OpenAlex 引用：11
- 标签：2024plus, core, paper, point-transformer, verified-openalex, 国际知名期刊-会议

## 核心看点
- 任务定位：低重叠点云配准
- 设计重点：把 SE(3) 等变卷积和等变 transformer 放到同一框架里，提升大位姿误差下的鲁棒性
- 阅读价值：它体现了几何对称性先验如何和 transformer 结合，特别适合机器人配准场景

## 原始笔记提炼
Partial point cloud registration is a challenging problem in robotics, especially when the robot undergoes a large transformation, causing a significant initial pose error and a low overlap between measurements. This letter proposes exploiting equivariant learning from 3D point clouds to improve registration robustness.

## 相关主题
- [[点云配准]]
- [[Point Transformer 主线]]
- [[Point Transformer 2024+ Top 20]]

## 相关论文
- [[PointDifformer]]：融合神经扩散与 transformer 的鲁棒配准方法。
- [[Point Tree Transformer]]：层次树注意力加线性复杂度的配准模型。
- [[Dynamic Cues-Assisted Transformer]]：利用动态线索减少干扰的配准 transformer。
- [[Point Transformer V3]]：强调简化、规模化与效率的主线升级版。

## 来源
- 原始笔记：[2024-se3et-se3-equivariant-transformer-for-low-overlap-point-cloud-registration.md](../raw/Papers/Notes/point-transformer-2024plus-top20/2024-se3et-se3-equivariant-transformer-for-low-overlap-point-cloud-registration.md)
- OpenAlex：https://openalex.org/W4401163479
- DOI：https://doi.org/10.1109/lra.2024.3436335
