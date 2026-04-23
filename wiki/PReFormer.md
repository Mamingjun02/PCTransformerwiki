PReFormer 是一篇 2024 年 International Journal of Applied Earth Observation and Geoinformation 的论文，聚焦内存受限条件下的点云语义分割。它的关键做法是用可逆函数和线性化自注意力降低训练内存开销，在当前知识库里最重要的价值是它非常适合和 PTv3 对照，前者强调规模化，后者强调训练与部署时的内存边界。

## 关键信息
- 原始标题：PReFormer: A memory-efficient transformer for point cloud semantic segmentation
- 年份：2024
- Venue：International Journal of Applied Earth Observation and Geoinformation
- CCF / 定位：国际知名期刊/会议
- OpenAlex 引用：19
- 标签：2024plus, core, paper, point-transformer, verified-openalex, 国际知名期刊-会议

## 核心看点
- 任务定位：内存受限条件下的点云语义分割
- 设计重点：用可逆函数和线性化自注意力降低训练内存开销
- 阅读价值：它非常适合和 PTv3 对照，前者强调规模化，后者强调训练与部署时的内存边界

## 原始笔记提炼
The success of transformer networks in the natural language processing and 2D vision domains has encouraged the adaptation of transformers to 3D computer vision tasks. However, most of the existing approaches employ standard backpropagation (SBP).

## 相关主题
- [[点云语义分割]]
- [[高效化与部署]]
- [[基础设施与遥感场景]]
- [[Point Transformer 2024+ Top 20]]

## 相关论文
- [[PointNAT]]：将邻域聚合与 transformer 结合的大场景分割路线。
- [[GEPT-Net]]：几何增强 Point Transformer，用于盾构隧道渗漏分割。
- [[Point Mask Transformer]]：把室外分割改写为 mask classification 的模型。
- [[Point Transformer V3]]：强调简化、规模化与效率的主线升级版。

## 来源
- 原始笔记：[2024-preformer-a-memory-efficient-transformer-for-point-cloud-semantic-segmentation.md](../raw/Papers/Notes/point-transformer-2024plus-top20/2024-preformer-a-memory-efficient-transformer-for-point-cloud-semantic-segmentation.md)
- OpenAlex：https://openalex.org/W4391998027
- DOI：https://doi.org/10.1016/j.jag.2024.103730
