---
title: "An aerial point cloud classification using point transformer via multi-feature fusion"
authors:
  - "Jiechen Pan"
  - "Jiayin Cao"
  - "Shuai Xing"
  - "Mofan Dai"
  - "J. Y. Liu"
  - "Xuying Wang"
  - "Yunsheng Zhang"
  - "Gaoshuang Huang"
year: 2025
venue: "Scientific Reports"
ccf: ""
openalex_cited_by: 3
openalex: "https://openalex.org/W4411854814"
doi: "https://doi.org/10.1038/s41598-025-02719-z"
tags:
  - paper
  - point-transformer
  - 2025plus
  - supplementary
  - aerial-point-cloud
---

# An aerial point cloud classification using point transformer via multi-feature fusion

- 推荐级别：补充
- 真实存在核验：OpenAlex 可检索
- 影响力参考：OpenAlex `cited_by_count = 3`（检索日期 2026-04-08）
- venue 判断：国际期刊 / 应用向补充

## AI 摘要（中文整理）

这篇工作针对大尺度城市航测点云分类，指出原始 `Point Transformer` 在局部 token 化过程中可能损失实例结构信息，进而影响对地物细粒度类别的区分。作者因此提出一个 `Point Transformer-based Multi-feature Fusion` 框架，把几何特征和点云原生特征在网络各阶段显式融合，再通过上采样模块恢复映射特征。论文在 `SensatUrban` 和 `DALES` 上给出的 mIoU 都优于对比方法，更偏应用落地和遥感城市场景。

## 为什么把它放补充

- 主题贴合，但 venue 强度不如前面几篇。
- 更偏遥感/航测场景，如果你后面关注 aerial LiDAR 或大规模城市点云，会比较有用。
- 它体现的是“如何给 Point Transformer 补结构性特征”，思路上仍值得看。

## 核验链接

- OpenAlex: https://openalex.org/W4411854814
- DOI: https://doi.org/10.1038/s41598-025-02719-z

