DAPoinTr 是一篇 2025 年 Proceedings of the AAAI Conference on Artificial Intelligence 的论文，聚焦跨域点云补全。它的关键做法是同时做全局序列级、token 级对齐和投票一致性约束，把 Point Transformer 从单域补全器推进成可迁移补全器，在当前知识库里最重要的价值是它是 Point Transformer 加 domain adaptation 最直接的样本，对跨数据集和跨传感器问题很有启发。

## 关键信息
- 原始标题：DAPoinTr: Domain Adaptive Point Transformer for Point Cloud Completion
- 年份：2025
- Venue：Proceedings of the AAAI Conference on Artificial Intelligence
- CCF / 定位：CCF A
- OpenAlex 引用：1
- 标签：2024plus, 2025plus, ccf-a, core, domain-adaptation, paper, point-transformer, verified-openalex

## 核心看点
- 任务定位：跨域点云补全
- 设计重点：同时做全局序列级、token 级对齐和投票一致性约束，把 Point Transformer 从单域补全器推进成可迁移补全器
- 阅读价值：它是 Point Transformer 加 domain adaptation 最直接的样本，对跨数据集和跨传感器问题很有启发

## 原始笔记提炼
Point Transformers (PoinTr) have shown great potential in point cloud completion recently. Nevertheless, effective domain adaptation that improves transferability toward target domains remains unexplored.

## 相关主题
- [[点云补全]]
- [[Point Transformer 主线]]
- [[基础设施与遥感场景]]
- [[Point Transformer 2024+ Top 20]]
- [[Point Transformer 2025+ 筛选]]

## 相关论文
- [[PointNAT]]：将邻域聚合与 transformer 结合的大场景分割路线。
- [[CRA-PCN]]：跨分辨率 transformer 的点云补全路线。
- [[Point Transformer V3]]：强调简化、规模化与效率的主线升级版。
- [[PointDifformer]]：融合神经扩散与 transformer 的鲁棒配准方法。

## 来源
- 原始笔记：[2025-dapointr-domain-adaptive-point-transformer-for-point-cloud-completion.md](../raw/Papers/Notes/point-transformer-2024plus-top20/2025-dapointr-domain-adaptive-point-transformer-for-point-cloud-completion.md)
- 原始笔记：[2025-dapointr-domain-adaptive-point-transformer.md](../raw/Papers/Notes/point-transformer-2025plus/2025-dapointr-domain-adaptive-point-transformer.md)
- PDF：[Papers//PDFs//point-transformer-2024plus-top20//2025-dapointr-domain-adaptive-point-transformer-for-point-cloud-completion.pdf](../raw/Papers//PDFs//point-transformer-2024plus-top20//2025-dapointr-domain-adaptive-point-transformer-for-point-cloud-completion.pdf)
- OpenAlex：https://openalex.org/W4409367426
- DOI：https://doi.org/10.1609/aaai.v39i5.32537
