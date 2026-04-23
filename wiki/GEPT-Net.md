GEPT-Net 是一篇 2025 年 ISPRS Journal of Photogrammetry and Remote Sensing 的论文，聚焦盾构隧道渗漏分割。它的关键做法是把 FPFH 几何描述子、序列化策略和几何增强通道注意力显式注入 Point Transformer，在当前知识库里最重要的价值是它是工程场景里几何先验如何进入 transformer 的最直观样本，非常适合拓展研究落地方向。

## 关键信息
- 原始标题：GEPT-Net: An efficient geometry enhanced point transformer for shield tunnel leakage segmentation
- 年份：2025
- Venue：ISPRS Journal of Photogrammetry and Remote Sensing
- OpenAlex 引用：5
- 标签：2025plus, international-journal, paper, point-transformer, segmentation

## 核心看点
- 任务定位：盾构隧道渗漏分割
- 设计重点：把 FPFH 几何描述子、序列化策略和几何增强通道注意力显式注入 Point Transformer
- 阅读价值：它是工程场景里几何先验如何进入 transformer 的最直观样本，非常适合拓展研究落地方向

## 原始笔记提炼
这篇论文把 `Point Transformer` 用到盾构隧道渗漏分割上，但不是简单换 backbone。作者抓住了渗漏通常集中在拼缝和螺栓孔等几何特征明显、强度较低的位置这个先验，在 Point Transformer 里显式融合了 `FPFH` 几何描述子、点云序列化策略和几何增强通道注意力模块。整体目标是在不明显增加计算量的情况下，让模型同时看懂“几何形状”和“强度差异”，从而更准确地定位渗漏区域。论文报告对 leakage 类别取得大约 `85% mIoU` 和 `89% accuracy`，并相对已有 2D/3D 方法有明显提升。

## 相关主题
- [[点云语义分割]]
- [[基础设施与遥感场景]]
- [[Point Transformer 2025+ 筛选]]

## 相关论文
- [[PointNAT]]：将邻域聚合与 transformer 结合的大场景分割路线。
- [[PReFormer]]：以可逆结构和线性注意力降内存的分割模型。
- [[Point Mask Transformer]]：把室外分割改写为 mask classification 的模型。
- [[3DGTN]]：双重自注意力结合全局与局部特征的分类分割模型。

## 来源
- 原始笔记：[2025-gept-net.md](../raw/Papers/Notes/point-transformer-2025plus/2025-gept-net.md)
- OpenAlex：https://openalex.org/W4407090753
- DOI：https://doi.org/10.1016/j.isprsjprs.2025.01.032
