Instant-NGP 是一篇 2022 年 ACM Transactions on Graphics 的论文，聚焦高效神经表示与场景重建底座。它的关键做法是用多分辨率哈希编码和 fully-fused CUDA 内核把神经表示训练与渲染速度大幅拉高，在当前知识库里最重要的价值是它不是 Point Transformer 论文，但能帮助理解后续点云建图和神经场系统为什么强调表示密度、吞吐与内存效率。

## 关键信息
- 原始标题：Instant neural graphics primitives with a multiresolution hash encoding
- 年份：2022
- Venue：ACM Transactions on Graphics
- 标签：paper

## 核心看点
- 任务定位：高效神经表示与场景重建底座
- 设计重点：用多分辨率哈希编码和 fully-fused CUDA 内核把神经表示训练与渲染速度大幅拉高
- 阅读价值：它不是 Point Transformer 论文，但能帮助理解后续点云建图和神经场系统为什么强调表示密度、吞吐与内存效率

## 原始笔记提炼
Neural graphics primitives, parameterized by fully connected neural networks, can be costly to train and evaluate. We reduce this cost with a versatile new input encoding that permits the use of a smaller network without sacrificing quality, thus significantly reducing the number of floating point and memory access operations: a small neural network is augmented by a multiresolution hash table of trainable feature ve...

## 相关主题
- [[SLAM 与神经表示]]
- [[高效化与部署]]

## 相关论文
- [[Point Transformer V3]]：强调简化、规模化与效率的主线升级版。
- [[PReFormer]]：以可逆结构和线性注意力降内存的分割模型。
- [[Point Tree Transformer]]：层次树注意力加线性复杂度的配准模型。
- [[Spiking Point Transformer]]：把 Point Transformer 推向脉冲网络和低功耗场景。

## 来源
- 原始笔记：[2022-instant-neural-graphics-primitives-with-a-multiresolution-hash-encoding.md](../raw/Papers/Notes/2022-instant-neural-graphics-primitives-with-a-multiresolution-hash-encoding.md)
- OpenAlex：https://openalex.org/W4221151978
- DOI：https://doi.org/10.1145/3528223.3530127
