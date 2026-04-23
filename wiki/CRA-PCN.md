CRA-PCN 是一篇 2024 年 AAAI 2024 的论文，聚焦点云补全中的跨分辨率特征聚合。它的关键做法是用层内和层间的 cross-resolution transformer 做 coarse-to-fine 补全，在当前知识库里最重要的价值是它说明 Point Transformer 思想如何进入生成式补全，而不是只停留在分类与分割任务里。

## 关键信息
- 原始标题：CRA-PCN: Point Cloud Completion with Intra- and Inter-level Cross-Resolution Transformers
- 年份：2024
- Venue：AAAI 2024
- CCF / 定位：CCF A
- OpenAlex 引用：15
- 标签：2024plus, ccf-a, paper, point-transformer, related, verified-openalex

## 核心看点
- 任务定位：点云补全中的跨分辨率特征聚合
- 设计重点：用层内和层间的 cross-resolution transformer 做 coarse-to-fine 补全
- 阅读价值：它说明 Point Transformer 思想如何进入生成式补全，而不是只停留在分类与分割任务里

## 原始笔记提炼
Point cloud completion is an indispensable task for recovering complete point clouds due to incompleteness caused by occlusion, limited sensor resolution, etc. The family of coarse-to-fine generation architectures has recently exhibited great success in point cloud completion and gradually became mainstream.

## 相关主题
- [[点云补全]]
- [[Point Transformer 主线]]
- [[Point Transformer 2024+ Top 20]]

## 相关论文
- [[DAPoinTr]]：面向跨域点云补全的 Point Transformer 适配方案。
- [[Point Transformer V3]]：强调简化、规模化与效率的主线升级版。
- [[PointNAT]]：将邻域聚合与 transformer 结合的大场景分割路线。
- [[PointDifformer]]：融合神经扩散与 transformer 的鲁棒配准方法。

## 来源
- 原始笔记：[2024-cra-pcn-point-cloud-completion-with-intra--and-inter-level-cross-resolution-transformers.md](../raw/Papers/Notes/point-transformer-2024plus-top20/2024-cra-pcn-point-cloud-completion-with-intra--and-inter-level-cross-resolution-transformers.md)
- PDF：[Papers//PDFs//point-transformer-2024plus-top20//2024-cra-pcn-point-cloud-completion-with-intra--and-inter-level-cross-resolution-transformers.pdf](../raw/Papers//PDFs//point-transformer-2024plus-top20//2024-cra-pcn-point-cloud-completion-with-intra--and-inter-level-cross-resolution-transformers.pdf)
- OpenAlex：https://openalex.org/W4393154253
- DOI：https://doi.org/10.1609/aaai.v38i5.28268
