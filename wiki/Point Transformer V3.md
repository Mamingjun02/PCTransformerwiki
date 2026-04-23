Point Transformer V3 是一篇 2024 年 CVPR 2024 的论文，聚焦面向大规模点云理解的通用 backbone 升级。它的关键做法是用序列化邻域映射替代精细 KNN，把重点放在规模、吞吐和内存效率上，在当前知识库里最重要的价值是它是 2024 年后主线里最强的认知锚点，决定了后续很多论文如何理解更简单但更强。

## 关键信息
- 原始标题：Point Transformer V3: Simpler, Faster, Stronger
- 年份：2024
- Venue：CVPR 2024
- CCF / 定位：CCF A
- OpenAlex 引用：341
- 标签：2024plus, ccf-a, core, paper, point-transformer, verified-openalex

## 核心看点
- 任务定位：面向大规模点云理解的通用 backbone 升级
- 设计重点：用序列化邻域映射替代精细 KNN，把重点放在规模、吞吐和内存效率上
- 阅读价值：它是 2024 年后主线里最强的认知锚点，决定了后续很多论文如何理解更简单但更强

## 原始笔记提炼
This paper is not motivated to seek innovation within the attention mechanism. Instead, it focuses on overcoming the existing trade-offs between accuracy and efficiency within the context of point cloud processing, leveraging the power of scale.

## 相关主题
- [[Point Transformer 主线]]
- [[高效化与部署]]
- [[Point Transformer 2024+ Top 20]]

## 相关论文
- [[Point Tree Transformer]]：层次树注意力加线性复杂度的配准模型。
- [[Spiking Point Transformer]]：把 Point Transformer 推向脉冲网络和低功耗场景。
- [[PointNAT]]：将邻域聚合与 transformer 结合的大场景分割路线。
- [[PointDifformer]]：融合神经扩散与 transformer 的鲁棒配准方法。

## 来源
- 原始笔记：[2024-point-transformer-v3-simpler-faster-stronger.md](../raw/Papers/Notes/point-transformer-2024plus-top20/2024-point-transformer-v3-simpler-faster-stronger.md)
- OpenAlex：https://openalex.org/W4402667891
- DOI：https://doi.org/10.1109/cvpr52733.2024.00463
