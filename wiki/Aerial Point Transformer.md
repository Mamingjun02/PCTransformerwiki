Aerial Point Transformer 是一篇 2025 年 Scientific Reports 的论文，聚焦航测大场景点云分类。它的关键做法是在 Point Transformer 各阶段显式融合几何特征和原生点特征，补回实例结构信息，在当前知识库里最重要的价值是它更偏应用向，但能让这套库补上遥感与城市场景下的多特征融合思路。

## 关键信息
- 原始标题：An aerial point cloud classification using point transformer via multi-feature fusion
- 年份：2025
- Venue：Scientific Reports
- OpenAlex 引用：3
- 标签：2025plus, aerial-point-cloud, paper, point-transformer, supplementary

## 核心看点
- 任务定位：航测大场景点云分类
- 设计重点：在 Point Transformer 各阶段显式融合几何特征和原生点特征，补回实例结构信息
- 阅读价值：它更偏应用向，但能让这套库补上遥感与城市场景下的多特征融合思路

## 原始笔记提炼
这篇工作针对大尺度城市航测点云分类，指出原始 `Point Transformer` 在局部 token 化过程中可能损失实例结构信息，进而影响对地物细粒度类别的区分。作者因此提出一个 `Point Transformer-based Multi-feature Fusion` 框架，把几何特征和点云原生特征在网络各阶段显式融合，再通过上采样模块恢复映射特征。论文在 `SensatUrban` 和 `DALES` 上给出的 mIoU 都优于对比方法，更偏应用落地和遥感城市场景。

## 相关主题
- [[点云分类]]
- [[基础设施与遥感场景]]
- [[Point Transformer 2025+ 筛选]]

## 相关论文
- [[PointNAT]]：将邻域聚合与 transformer 结合的大场景分割路线。
- [[3DGTN]]：双重自注意力结合全局与局部特征的分类分割模型。
- [[PReFormer]]：以可逆结构和线性注意力降内存的分割模型。
- [[Spiking Point Transformer]]：把 Point Transformer 推向脉冲网络和低功耗场景。

## 来源
- 原始笔记：[2025-aerial-point-cloud-classification-via-point-transformer.md](../raw/Papers/Notes/point-transformer-2025plus/2025-aerial-point-cloud-classification-via-point-transformer.md)
- OpenAlex：https://openalex.org/W4411854814
- DOI：https://doi.org/10.1038/s41598-025-02719-z
