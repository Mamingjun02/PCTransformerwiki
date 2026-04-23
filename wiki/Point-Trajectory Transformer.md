Point-Trajectory Transformer 是一篇 2024 年 CVPR 2024 的论文，聚焦时序 LiDAR 3D 目标检测。它的关键做法是联合当前帧点云对象和历史轨迹，用 transformer 建模时序交互并减轻 memory bank 负担，在当前知识库里最重要的价值是它是本库里最典型的时序检测论文，适合理解 transformer 怎样处理轨迹和历史上下文。

## 关键信息
- 原始标题：PTT: Point-Trajectory Transformer for Efficient Temporal 3D Object Detection
- 年份：2024
- Venue：CVPR 2024
- CCF / 定位：CCF A
- OpenAlex 引用：14
- 标签：2024plus, ccf-a, paper, point-transformer, related, verified-openalex

## 核心看点
- 任务定位：时序 LiDAR 3D 目标检测
- 设计重点：联合当前帧点云对象和历史轨迹，用 transformer 建模时序交互并减轻 memory bank 负担
- 阅读价值：它是本库里最典型的时序检测论文，适合理解 transformer 怎样处理轨迹和历史上下文

## 原始笔记提炼
Recent temporal LiDAR-based 3D object detectors achieve promising performance based on the two-stage proposal-based approach. They generate 3D box candidates from the first-stage dense detector, followed by different temporal aggregation methods.

## 相关主题
- [[3D 检测与跟踪]]
- [[Point Transformer 主线]]
- [[Point Transformer 2024+ Top 20]]

## 相关论文
- [[Point Transformer V3]]：强调简化、规模化与效率的主线升级版。
- [[PointNAT]]：将邻域聚合与 transformer 结合的大场景分割路线。
- [[PointDifformer]]：融合神经扩散与 transformer 的鲁棒配准方法。
- [[3DGTN]]：双重自注意力结合全局与局部特征的分类分割模型。

## 来源
- 原始笔记：[2024-ptt-point-trajectory-transformer-for-efficient-temporal-3d-object-detection.md](../raw/Papers/Notes/point-transformer-2024plus-top20/2024-ptt-point-trajectory-transformer-for-efficient-temporal-3d-object-detection.md)
- OpenAlex：https://openalex.org/W4402715759
- DOI：https://doi.org/10.1109/cvpr52733.2024.01415
