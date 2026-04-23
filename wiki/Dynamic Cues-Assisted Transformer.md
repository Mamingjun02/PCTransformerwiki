Dynamic Cues-Assisted Transformer 是一篇 2024 年 CVPR 2024 的论文，聚焦鲁棒点云配准中的匹配约束。它的关键做法是用动态线索约束注意力范围，减少无关区域对粗到细匹配的干扰，在当前知识库里最重要的价值是它体现了不是让注意力看得更多，而是让注意力看得更准的配准设计思路。

## 关键信息
- 原始标题：Dynamic Cues-Assisted Transformer for Robust Point Cloud Registration
- 年份：2024
- Venue：CVPR 2024
- CCF / 定位：CCF A
- OpenAlex 引用：13
- 标签：2024plus, ccf-a, paper, point-transformer, related, verified-openalex

## 核心看点
- 任务定位：鲁棒点云配准中的匹配约束
- 设计重点：用动态线索约束注意力范围，减少无关区域对粗到细匹配的干扰
- 阅读价值：它体现了不是让注意力看得更多，而是让注意力看得更准的配准设计思路

## 原始笔记提炼
Point Cloud Registration is a critical and challenging task in computer vision. Recent advancements have pre-dominantly embraced a coarse-to-fine matching mechanism, with the key to matching the superpoints located in patches with interframe consistent structures.

## 相关主题
- [[点云配准]]
- [[Point Transformer 主线]]
- [[Point Transformer 2024+ Top 20]]

## 相关论文
- [[PointDifformer]]：融合神经扩散与 transformer 的鲁棒配准方法。
- [[SE3ET]]：面向低重叠配准的 SE(3) 等变 transformer。
- [[Point Tree Transformer]]：层次树注意力加线性复杂度的配准模型。
- [[Point Transformer V3]]：强调简化、规模化与效率的主线升级版。

## 来源
- 原始笔记：[2024-dynamic-cues-assisted-transformer-for-robust-point-cloud-registration.md](../raw/Papers/Notes/point-transformer-2024plus-top20/2024-dynamic-cues-assisted-transformer-for-robust-point-cloud-registration.md)
- OpenAlex：https://openalex.org/W4402774465
- DOI：https://doi.org/10.1109/cvpr52733.2024.02050
