这份索引页列出当前 `wiki` 里的全部主题与论文入口，便于从总览、主题和单篇论文三个层次来回导航。

## 导航与入口
- [[INDEX]]：当前维基的总索引。
- [[知识库总览]]：说明本库范围、结构和主要入口。
- [[研究路线图]]：给出从主线到任务再到研究问题的阅读顺序。
- [[Point Transformer 2024+ Top 20]]：2024 年后主线与高影响力相关论文导航。
- [[Point Transformer 2025+ 筛选]]：2025 年后优先阅读名单。

## 主题页
- [[Point Transformer 主线]]：这条主线关心的已经不只是把 self-attention 用到点云，而是如何在保持几何表达能力的同时，处理规模、效率、场景迁移和任务泛化。
- [[点云分类]]：在这套材料里，点云分类不只是一个基础任务，还承担着验证 backbone 泛化性、效率与部署潜力的角色。
- [[点云语义分割]]：语义分割是当前库里材料最密集的方向，最能看到 Point Transformer 从 backbone 设计、监督方式到统一任务建模的多线并进。
- [[点云配准]]：配准方向最值得注意的变化是：论文越来越强调几何约束、低重叠鲁棒性和复杂度控制，而不是单纯扩大注意力范围。
- [[点云补全]]：补全方向在这套材料里数量不多，但非常适合观察 Point Transformer 如何处理跨尺度特征和跨域泛化。
- [[3D 检测与跟踪]]：检测与跟踪页展示了 Point Transformer 思想如何从静态理解走向时序建模，并开始显式利用轨迹、BEV 等中间表示。
- [[表面重建与上采样]]：这一页关注如何把离散点云变得更致密、更连续，对应的是 transformer 在几何重建链路里的另一条使用方式。
- [[预训练与跨模态]]：这条线关心的是：点云数据不够大、标注不够全时，能不能借图像或通用视觉大模型的表示能力来补 3D。
- [[高效化与部署]]：高效化不再只是工程优化，而已经成为 Point Transformer 主线设计的一部分，包括速度、显存、线性复杂度和低功耗。
- [[SLAM 与神经表示]]：这条线把点云 transformer 的想法拉回系统视角，关心的是如何把稀疏点、神经表示和实时建图与重建组合起来。
- [[基础设施与遥感场景]]：这页汇总了更贴近工程落地的材料，包括遥感航测、户外大场景和基础设施缺陷检测，能帮助把通用模型转成真实场景问题。

## 论文页
- [[3DGTN]]：双重自注意力结合全局与局部特征的分类分割模型。
- [[Aerial Point Transformer]]：面向航测点云分类的多特征融合 Point Transformer。
- [[CRA-PCN]]：跨分辨率 transformer 的点云补全路线。
- [[DAPoinTr]]：面向跨域点云补全的 Point Transformer 适配方案。
- [[Dynamic Cues-Assisted Transformer]]：利用动态线索减少干扰的配准 transformer。
- [[Frozen CLIP Transformer]]：借 frozen CLIP 做 3D 点云编码与迁移的路线。
- [[GEPT-Net]]：几何增强 Point Transformer，用于盾构隧道渗漏分割。
- [[GridFormer]]：点与网格注意力结合的表面重建模型。
- [[Instant-NGP]]：多分辨率哈希编码的高效神经表示基石。
- [[OneFormer3D]]：统一语义、实例与全景分割的 transformer。
- [[PReFormer]]：以可逆结构和线性注意力降内存的分割模型。
- [[Pix4Point]]：借图像预训练 transformer 增强 3D 点云理解。
- [[Point Mask Transformer]]：把室外分割改写为 mask classification 的模型。
- [[Point Transformer V3]]：强调简化、规模化与效率的主线升级版。
- [[Point Tree Transformer]]：层次树注意力加线性复杂度的配准模型。
- [[Point-BEV Fusion Tracking]]：点云与 BEV 融合的 3D 跟踪路线。
- [[Point-SLAM]]：用神经点云表示同时做跟踪与建图的 SLAM 工作。
- [[Point-Trajectory Transformer]]：时间序列 3D 检测中的轨迹 transformer。
- [[PointCT]]：面向弱监督分割的中心注意力路线。
- [[PointDifformer]]：融合神经扩散与 transformer 的鲁棒配准方法。
- [[PointNAT]]：将邻域聚合与 transformer 结合的大场景分割路线。
- [[SE3ET]]：面向低重叠配准的 SE(3) 等变 transformer。
- [[Spiking Point Transformer]]：把 Point Transformer 推向脉冲网络和低功耗场景。
- [[TULIP]]：面向 LiDAR 上采样的 transformer。
