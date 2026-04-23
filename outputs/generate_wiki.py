from pathlib import Path
from collections import defaultdict
import re

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'raw' / 'Papers' / 'Notes'
WIKI = ROOT / 'wiki'
WIKI.mkdir(exist_ok=True)


def clean_text(text: str) -> str:
    return text.replace('\r\n', '\n').replace('\r', '\n')


def parse_sections(body: str):
    matches = list(re.finditer(r'^##\s+(.+)$', body, re.M))
    sections = {}
    for i, m in enumerate(matches):
        name = m.group(1).strip()
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(body)
        sections[name] = body[start:end].strip()
    return sections


def parse_note(path: Path):
    text = clean_text(path.read_text(encoding='utf-8', errors='replace'))
    body = text
    if text.startswith('---\n'):
        parts = text.split('---\n', 2)
        if len(parts) >= 3:
            body = parts[2]
    meta = {}
    for key in ['title', 'venue', 'ccf', 'doi', 'openalex', 'paper_url', 'pdf']:
        m = re.search(rf'^{key}:\s*"?(.*?)"?\s*$', text, re.M)
        meta[key] = m.group(1).strip() if m else ''
    for key in ['year', 'openalex_cited_by']:
        m = re.search(rf'^{key}:\s*(\d+)\s*$', text, re.M)
        meta[key] = int(m.group(1)) if m else None
    tags = []
    m = re.search(r'^tags:\s*\n((?:\s+-\s.*\n)+)', text, re.M)
    if m:
        for line in m.group(1).splitlines():
            line = line.strip()
            if line.startswith('- '):
                tags.append(line[2:].strip())
    sections = parse_sections(body)
    excerpt = ''
    for key in ['AI 摘要（中文整理）', 'Abstract', '说明', '额外说明', '为什么值得先审', '为什么把它放补充', '为什么我还保留它']:
        if key in sections and sections[key].strip():
            excerpt = re.sub(r'\s+', ' ', sections[key]).strip()
            break
    return {
        'path': path,
        'meta': meta,
        'sections': sections,
        'tags': tags,
        'excerpt': excerpt,
    }


notes_by_title = defaultdict(list)
for path in sorted(RAW.rglob('*.md')):
    note = parse_note(path)
    title = note['meta']['title'] or path.stem
    notes_by_title[title].append(note)


PAPERS = {
    'Instant neural graphics primitives with a multiresolution hash encoding': {
        'page': 'Instant-NGP',
        'topics': ['SLAM 与神经表示', '高效化与部署'],
        'task': '高效神经表示与场景重建底座',
        'innovation': '用多分辨率哈希编码和 fully-fused CUDA 内核把神经表示训练与渲染速度大幅拉高',
        'why': '它不是 Point Transformer 论文，但能帮助理解后续点云建图和神经场系统为什么强调表示密度、吞吐与内存效率',
        'group': 'foundation',
        'index_desc': '多分辨率哈希编码的高效神经表示基石。',
    },
    'Point-SLAM: Dense Neural Point Cloud-based SLAM': {
        'page': 'Point-SLAM',
        'topics': ['SLAM 与神经表示', '点云配准'],
        'task': '神经点云 SLAM 与 RGB-D 建图',
        'innovation': '把神经场特征锚定在可动态生长的点云上，用统一的点表示同时做 tracking 和 mapping',
        'why': '它把点云表示、重渲染优化和 SLAM 系统闭环接起来，是本库里最接近点云建图系统化落地的一篇',
        'group': 'foundation',
        'index_desc': '用神经点云表示同时做跟踪与建图的 SLAM 工作。',
    },
    '3DGTN: 3-D Dual-Attention GLocal Transformer Network for Point Cloud Classification and Segmentation': {
        'page': '3DGTN',
        'topics': ['Point Transformer 主线', '点云分类', '点云语义分割'],
        'task': '兼顾分类与分割的点云表征学习',
        'innovation': '通过点补丁注意力和通道注意力联合建模全局与局部上下文',
        'why': '它代表了一类试图同时强化局部几何和全局语义的双注意力路线，适合与更轻更大的主线模型对照阅读',
        'group': 'core',
        'index_desc': '双重自注意力结合全局与局部特征的分类分割模型。',
    },
    'CRA-PCN: Point Cloud Completion with Intra- and Inter-level Cross-Resolution Transformers': {
        'page': 'CRA-PCN',
        'topics': ['点云补全', 'Point Transformer 主线'],
        'task': '点云补全中的跨分辨率特征聚合',
        'innovation': '用层内和层间的 cross-resolution transformer 做 coarse-to-fine 补全',
        'why': '它说明 Point Transformer 思想如何进入生成式补全，而不是只停留在分类与分割任务里',
        'group': 'related',
        'index_desc': '跨分辨率 transformer 的点云补全路线。',
    },
    'Dynamic Cues-Assisted Transformer for Robust Point Cloud Registration': {
        'page': 'Dynamic Cues-Assisted Transformer',
        'topics': ['点云配准', 'Point Transformer 主线'],
        'task': '鲁棒点云配准中的匹配约束',
        'innovation': '用动态线索约束注意力范围，减少无关区域对粗到细匹配的干扰',
        'why': '它体现了不是让注意力看得更多，而是让注意力看得更准的配准设计思路',
        'group': 'related',
        'index_desc': '利用动态线索减少干扰的配准 transformer。',
    },
    'Exploring Point-BEV Fusion for 3D Point Cloud Object Tracking With Transformer': {
        'page': 'Point-BEV Fusion Tracking',
        'topics': ['3D 检测与跟踪', '预训练与跨模态'],
        'task': '3D 点云目标跟踪中的点云与 BEV 融合',
        'innovation': '把模板点云、搜索区域和 BEV 表征放进 coarse-to-fine 的 transformer 跟踪框架',
        'why': '它展示了 transformer 在时序跟踪场景里的跨表示融合能力，对自动驾驶场景很有参考价值',
        'group': 'related',
        'index_desc': '点云与 BEV 融合的 3D 跟踪路线。',
    },
    'Frozen CLIP Transformer Is an Efficient Point Cloud Encoder': {
        'page': 'Frozen CLIP Transformer',
        'topics': ['预训练与跨模态', 'Point Transformer 主线'],
        'task': '把 2D 预训练能力迁移到 3D 点云编码',
        'innovation': '冻结 CLIP transformer，只学习 3D token 到视觉语义空间的适配',
        'why': '它回答了点云数据少时，能不能借现成大模型这一关键问题，是跨模态路线的代表作',
        'group': 'related',
        'index_desc': '借 frozen CLIP 做 3D 点云编码与迁移的路线。',
    },
    'GridFormer: Point-Grid Transformer for Surface Reconstruction': {
        'page': 'GridFormer',
        'topics': ['表面重建与上采样', 'SLAM 与神经表示'],
        'task': '离散点云到连续表面的重建',
        'innovation': '通过点特征和规则网格特征之间的 point-grid transformer 同时保留细节和效率',
        'why': '它连接了点云 transformer 与隐式重建问题，适合补足几何建模视角',
        'group': 'related',
        'index_desc': '点与网格注意力结合的表面重建模型。',
    },
    'OneFormer3D: One Transformer for Unified Point Cloud Segmentation': {
        'page': 'OneFormer3D',
        'topics': ['点云语义分割', '预训练与跨模态'],
        'task': '统一语义、实例和全景分割',
        'innovation': '用一组可学习 kernel 和统一 decoder 同时处理实例查询与语义查询',
        'why': '它体现了从单任务分割器走向统一分割框架的趋势，适合拉高任务视角',
        'group': 'related',
        'index_desc': '统一语义、实例与全景分割的 transformer。',
    },
    'Pix4Point: Image Pretrained Standard Transformers for 3D Point Cloud Understanding': {
        'page': 'Pix4Point',
        'topics': ['预训练与跨模态', 'Point Transformer 主线'],
        'task': '图像预训练向点云理解的迁移',
        'innovation': '通过渐进式点补丁嵌入，把标准视觉 transformer 更平滑地迁移到 3D 点云任务',
        'why': '它和 Frozen CLIP Transformer 一起构成本库里最清晰的跨模态预训练分支',
        'group': 'related',
        'index_desc': '借图像预训练 transformer 增强 3D 点云理解。',
    },
    'Point Transformer V3: Simpler, Faster, Stronger': {
        'page': 'Point Transformer V3',
        'topics': ['Point Transformer 主线', '高效化与部署'],
        'task': '面向大规模点云理解的通用 backbone 升级',
        'innovation': '用序列化邻域映射替代精细 KNN，把重点放在规模、吞吐和内存效率上',
        'why': '它是 2024 年后主线里最强的认知锚点，决定了后续很多论文如何理解更简单但更强',
        'group': 'core',
        'index_desc': '强调简化、规模化与效率的主线升级版。',
    },
    'PointCT: Point Central Transformer Network for Weakly-supervised Point Cloud Semantic Segmentation': {
        'page': 'PointCT',
        'topics': ['点云语义分割', 'Point Transformer 主线'],
        'task': '弱监督点云语义分割',
        'innovation': '围绕中心点构造 central-based attention，在稀缺标注下增强未标注点表示',
        'why': '它说明 Point Transformer 家族并不只追求 fully supervised SOTA，还在往低标注成本方向延展',
        'group': 'core',
        'index_desc': '面向弱监督分割的中心注意力路线。',
    },
    'PointDifformer: Robust Point Cloud Registration With Neural Diffusion and Transformer': {
        'page': 'PointDifformer',
        'topics': ['点云配准', 'Point Transformer 主线'],
        'task': '噪声和扰动条件下的鲁棒配准',
        'innovation': '把图神经 PDE、heat kernel signature 与 transformer 注意力结合起来提升关键点匹配鲁棒性',
        'why': '它代表了把显式几何先验注入 transformer 配准的一条重要路线',
        'group': 'core',
        'index_desc': '融合神经扩散与 transformer 的鲁棒配准方法。',
    },
    'PointNAT: Large-Scale Point Cloud Semantic Segmentation via Neighbor Aggregation With Transformer': {
        'page': 'PointNAT',
        'topics': ['Point Transformer 主线', '点云语义分割', '基础设施与遥感场景'],
        'task': '大规模场景点云语义分割',
        'innovation': '把邻域聚合和 transformer 一起设计，而不是把局部和全局两套模块松散拼接',
        'why': '它是把 Point Transformer 主线推向大场景分割的代表样本，尤其适合遥感与室外场景阅读',
        'group': 'core',
        'index_desc': '将邻域聚合与 transformer 结合的大场景分割路线。',
    },
    'PReFormer: A memory-efficient transformer for point cloud semantic segmentation': {
        'page': 'PReFormer',
        'topics': ['点云语义分割', '高效化与部署', '基础设施与遥感场景'],
        'task': '内存受限条件下的点云语义分割',
        'innovation': '用可逆函数和线性化自注意力降低训练内存开销',
        'why': '它非常适合和 PTv3 对照，前者强调规模化，后者强调训练与部署时的内存边界',
        'group': 'core',
        'index_desc': '以可逆结构和线性注意力降内存的分割模型。',
    },
    'PTT: Point-Trajectory Transformer for Efficient Temporal 3D Object Detection': {
        'page': 'Point-Trajectory Transformer',
        'topics': ['3D 检测与跟踪', 'Point Transformer 主线'],
        'task': '时序 LiDAR 3D 目标检测',
        'innovation': '联合当前帧点云对象和历史轨迹，用 transformer 建模时序交互并减轻 memory bank 负担',
        'why': '它是本库里最典型的时序检测论文，适合理解 transformer 怎样处理轨迹和历史上下文',
        'group': 'related',
        'index_desc': '时间序列 3D 检测中的轨迹 transformer。',
    },
    'SE3ET: SE(3)-Equivariant Transformer for Low-Overlap Point Cloud Registration': {
        'page': 'SE3ET',
        'topics': ['点云配准', 'Point Transformer 主线'],
        'task': '低重叠点云配准',
        'innovation': '把 SE(3) 等变卷积和等变 transformer 放到同一框架里，提升大位姿误差下的鲁棒性',
        'why': '它体现了几何对称性先验如何和 transformer 结合，特别适合机器人配准场景',
        'group': 'core',
        'index_desc': '面向低重叠配准的 SE(3) 等变 transformer。',
    },
    'TULIP: Transformer for Upsampling of LiDAR Point Clouds': {
        'page': 'TULIP',
        'topics': ['表面重建与上采样', '3D 检测与跟踪'],
        'task': 'LiDAR 点云上采样',
        'innovation': '在 range image 范式里重设 patch 和 window 几何，使 Swin 式结构更适配 LiDAR 稀疏特性',
        'why': '它展示了 transformer 在传感器分辨率增强上的用途，对低线数 LiDAR 场景很实用',
        'group': 'related',
        'index_desc': '面向 LiDAR 上采样的 transformer。',
    },
    'DAPoinTr: Domain Adaptive Point Transformer for Point Cloud Completion': {
        'page': 'DAPoinTr',
        'topics': ['点云补全', 'Point Transformer 主线', '基础设施与遥感场景'],
        'task': '跨域点云补全',
        'innovation': '同时做全局序列级、token 级对齐和投票一致性约束，把 Point Transformer 从单域补全器推进成可迁移补全器',
        'why': '它是 Point Transformer 加 domain adaptation 最直接的样本，对跨数据集和跨传感器问题很有启发',
        'group': 'core',
        'index_desc': '面向跨域点云补全的 Point Transformer 适配方案。',
    },
    'Point Mask Transformer for Outdoor Point Cloud Semantic Segmentation': {
        'page': 'Point Mask Transformer',
        'topics': ['点云语义分割', '基础设施与遥感场景'],
        'task': '室外点云语义分割',
        'innovation': '把逐点分类改写成 mask classification，并为大规模稀疏户外点云设计专门组件',
        'why': '虽然 venue 不是 A/B，但它代表了 Point Transformer 家族吸收 mask-based 统一分割思路的方向',
        'group': 'supplementary',
        'index_desc': '把室外分割改写为 mask classification 的模型。',
    },
    'Point Tree Transformer for Point Cloud Registration': {
        'page': 'Point Tree Transformer',
        'topics': ['点云配准', '高效化与部署', 'Point Transformer 主线'],
        'task': '高效点云配准',
        'innovation': '通过层次树结构逐步收缩注意范围，把复杂度压到线性级别并突出关键局部结构',
        'why': '它非常适合建图与对齐方向，因为它把局部结构选择和复杂度控制放在同一设计里',
        'group': 'core',
        'index_desc': '层次树注意力加线性复杂度的配准模型。',
    },
    'Spiking Point Transformer for Point Cloud Classification': {
        'page': 'Spiking Point Transformer',
        'topics': ['点云分类', '高效化与部署', 'Point Transformer 主线'],
        'task': '低功耗点云分类',
        'innovation': '把 Point Transformer 和脉冲神经网络结合，通过直接编码和新型脉冲神经元降低计算与能耗',
        'why': '它为 Point Transformer 的轻量化和边缘部署打开了很清晰的一条路',
        'group': 'core',
        'index_desc': '把 Point Transformer 推向脉冲网络和低功耗场景。',
    },
    'An aerial point cloud classification using point transformer via multi-feature fusion': {
        'page': 'Aerial Point Transformer',
        'topics': ['点云分类', '基础设施与遥感场景'],
        'task': '航测大场景点云分类',
        'innovation': '在 Point Transformer 各阶段显式融合几何特征和原生点特征，补回实例结构信息',
        'why': '它更偏应用向，但能让这套库补上遥感与城市场景下的多特征融合思路',
        'group': 'supplementary',
        'index_desc': '面向航测点云分类的多特征融合 Point Transformer。',
    },
    'GEPT-Net: An efficient geometry enhanced point transformer for shield tunnel leakage segmentation': {
        'page': 'GEPT-Net',
        'topics': ['点云语义分割', '基础设施与遥感场景'],
        'task': '盾构隧道渗漏分割',
        'innovation': '把 FPFH 几何描述子、序列化策略和几何增强通道注意力显式注入 Point Transformer',
        'why': '它是工程场景里几何先验如何进入 transformer 的最直观样本，非常适合拓展研究落地方向',
        'group': 'core',
        'index_desc': '几何增强 Point Transformer，用于盾构隧道渗漏分割。',
    },
}

SURVEY_PAGES = {
    'Point Transformer 2024+ Top 20': {
        'summary': 'Point Transformer 2024+ Top 20 是对 `raw` 中现有筛选笔记的再组织，用来快速区分主线核心论文和高影响力相关论文，适合作为进入这套知识库的第一张导航图。',
        'core': ['Point Transformer V3', 'PointNAT', 'PointDifformer', '3DGTN', 'PReFormer', 'PointCT', 'Spiking Point Transformer', 'DAPoinTr', 'Point Tree Transformer', 'Point Mask Transformer', 'SE3ET'],
        'related': ['OneFormer3D', 'Frozen CLIP Transformer', 'GridFormer', 'CRA-PCN', 'TULIP', 'Point-Trajectory Transformer', 'Dynamic Cues-Assisted Transformer', 'Point-BEV Fusion Tracking', 'Pix4Point'],
        'source': '../raw/Papers/Notes/point-transformer-2024plus-top20/README-point-transformer-2024plus-top20.md',
    },
    'Point Transformer 2025+ 筛选': {
        'summary': 'Point Transformer 2025+ 筛选聚焦 2025 年之后更值得优先投入时间的论文，适合在掌握 2024 主线之后，用来快速判断下一批阅读对象。',
        'priority': ['Spiking Point Transformer', 'DAPoinTr', 'Point Tree Transformer', 'GEPT-Net'],
        'supplementary': ['Point Mask Transformer', 'Aerial Point Transformer'],
        'source': '../raw/Papers/Notes/point-transformer-2025plus/README-point-transformer-2025plus.md',
    },
}

TOPIC_PAGES = {
    '知识库总览': {
        'summary': '这套维基围绕 `raw/Papers/Notes` 中已有的论文笔记构建，核心主题是 2024-2025 年的 Point Transformer 演进，同时保留了与 SLAM、神经表示、遥感和基础设施场景相关的外延资料。',
        'sections': [
            ('当前覆盖', ['主线资料：[[Point Transformer 2024+ Top 20]]、[[Point Transformer 2025+ 筛选]]。', '任务维度：[[点云分类]]、[[点云语义分割]]、[[点云配准]]、[[点云补全]]、[[3D 检测与跟踪]]、[[表面重建与上采样]]。', '方法维度：[[Point Transformer 主线]]、[[预训练与跨模态]]、[[高效化与部署]]、[[SLAM 与神经表示]]、[[基础设施与遥感场景]]。']),
            ('如何使用', ['如果你是第一次读这批材料，先看 [[研究路线图]]，再从 [[Point Transformer V3]]、[[PointNAT]]、[[Point Tree Transformer]] 和 [[Point-SLAM]] 四篇起步。', '如果你是按任务找资料，就从对应主题页进入，再回到各篇论文页看具体来源和关联。', '如果后面继续往 `raw` 里加新笔记，优先更新对应主题页和 [[INDEX]]。']),
            ('来源', ['仓库规则：[CODEX.md](../CODEX.md)。', '总导航：[[INDEX]]。']),
        ],
    },
    '研究路线图': {
        'summary': '如果目标是把这批材料真正转成研究直觉，最稳妥的路线不是按年份顺序读完，而是先建立主线，再按任务扩展，最后回到你自己的建图或理解问题上组合方法。',
        'sections': [
            ('第一轮：先搭主线骨架', ['[[Point Transformer V3]]：理解 2024 年后主线为什么强调简单、规模和效率。', '[[PointNAT]]：理解主线 backbone 如何落到大规模场景语义分割。', '[[Point Tree Transformer]]：理解配准方向如何处理局部结构选择与复杂度。', '[[Point-SLAM]]：把上面的点表示思路接到真实建图系统里。']),
            ('第二轮：按任务扩展', ['分类：[[Spiking Point Transformer]]、[[3DGTN]]、[[Aerial Point Transformer]]。', '分割：[[OneFormer3D]]、[[PointCT]]、[[PReFormer]]、[[GEPT-Net]]。', '配准：[[PointDifformer]]、[[SE3ET]]、[[Dynamic Cues-Assisted Transformer]]。', '补全：[[DAPoinTr]]、[[CRA-PCN]]。']),
            ('第三轮：围绕你的研究方向收敛', ['如果偏建图与定位：重点串联 [[Point-SLAM]]、[[Point Tree Transformer]]、[[PointDifformer]]、[[SE3ET]]。', '如果偏场景理解：重点串联 [[PointNAT]]、[[PointCT]]、[[OneFormer3D]]、[[Point Mask Transformer]]。', '如果偏效率与部署：重点串联 [[Point Transformer V3]]、[[PReFormer]]、[[Spiking Point Transformer]]、[[Instant-NGP]]。', '如果偏工程落地：重点串联 [[GEPT-Net]]、[[Aerial Point Transformer]]、[[DAPoinTr]]、[[TULIP]]。']),
            ('我从这批材料里看到的研究机会', ['把 [[Point Transformer V3]] 这类高效 backbone 的设计迁移到 [[Point-SLAM]] 这种系统级方法里。', '把 [[Point Tree Transformer]]、[[SE3ET]]、[[GEPT-Net]] 这类几何先验设计，整理成一条几何约束如何进入 transformer 的方法线。', '把 [[DAPoinTr]] 的跨域思路和 [[基础设施与遥感场景]] 里的工程数据联系起来，做跨场景泛化。']),
        ],
    },
    'Point Transformer 主线': {
        'summary': '这条主线关心的已经不只是把 self-attention 用到点云，而是如何在保持几何表达能力的同时，处理规模、效率、场景迁移和任务泛化。',
        'sections': [
            ('优先阅读', ['[[Point Transformer V3]]：主线升级的总入口。', '[[PointNAT]]：大场景分割里的主线代表。', '[[Point Tree Transformer]]：把主线带入配准并解决复杂度问题。', '[[DAPoinTr]]：把主线带入跨域补全。', '[[Spiking Point Transformer]]：把主线带向低功耗部署。']),
            ('这批材料呈现出的趋势', ['越来越少的工作执着于更复杂的注意力公式，更多工作开始围绕采样、邻域组织、序列化和复杂度控制。', '主线论文正在从单一任务 backbone 演化为跨任务组件，分割、配准、补全和部署都能看到 Point Transformer 家族。', '几何先验没有消失，而是被重新嵌进 transformer 结构里，例如 [[Point Tree Transformer]]、[[SE3ET]] 和 [[GEPT-Net]]。']),
            ('关联页面', ['[[Point Transformer 2024+ Top 20]]', '[[Point Transformer 2025+ 筛选]]', '[[高效化与部署]]', '[[研究路线图]]']),
        ],
    },
    '点云分类': {
        'summary': '在这套材料里，点云分类不只是一个基础任务，还承担着验证 backbone 泛化性、效率与部署潜力的角色。',
        'sections': [
            ('优先阅读', ['[[Spiking Point Transformer]]：分类方向里最有新意的一篇，突出低功耗与 SNN。', '[[3DGTN]]：看双注意力如何同时抓局部和全局。', '[[Aerial Point Transformer]]：看遥感城市场景里的多特征融合。']),
            ('观察到的重点', ['分类论文常常先暴露 backbone 的效率边界，因此和 [[高效化与部署]] 强相关。', '分类里开始出现更强的结构先验和应用先验，而不是只靠更深的网络堆叠。']),
            ('关联页面', ['[[Point Transformer 主线]]', '[[基础设施与遥感场景]]']),
        ],
    },
    '点云语义分割': {
        'summary': '语义分割是当前库里材料最密集的方向，最能看到 Point Transformer 从 backbone 设计、监督方式到统一任务建模的多线并进。',
        'sections': [
            ('优先阅读', ['[[PointNAT]]：大规模场景分割的核心样本。', '[[PointCT]]：弱监督分割的代表。', '[[PReFormer]]：内存受限场景下的高效分割。', '[[OneFormer3D]]：统一语义、实例和全景分割。', '[[GEPT-Net]]：工程场景里的几何增强分割。']),
            ('观察到的重点', ['分割方向最清楚地呈现了从逐点分类到更高层语义建模的演化，[[Point Mask Transformer]] 和 [[OneFormer3D]] 很典型。', '大场景和工程场景对内存、采样和邻域组织的要求极高，因此 [[PointNAT]]、[[PReFormer]] 和 [[GEPT-Net]] 值得放在一起看。']),
            ('关联页面', ['[[基础设施与遥感场景]]', '[[高效化与部署]]']),
        ],
    },
    '点云配准': {
        'summary': '配准方向最值得注意的变化是：论文越来越强调几何约束、低重叠鲁棒性和复杂度控制，而不是单纯扩大注意力范围。',
        'sections': [
            ('优先阅读', ['[[Point Tree Transformer]]：层次树注意力与线性复杂度。', '[[PointDifformer]]：显式几何先验注入。', '[[SE3ET]]：等变性先验。', '[[Dynamic Cues-Assisted Transformer]]：约束注意力干扰。', '[[Point-SLAM]]：系统层面把配准和跟踪接到建图上。']),
            ('观察到的重点', ['配准论文普遍更强调局部结构可靠性，说明点云 transformer 在这类任务里更依赖几何归纳偏置。', '如果你的目标是建图或重定位，配准页和 [[SLAM 与神经表示]] 应该一起读。']),
            ('关联页面', ['[[SLAM 与神经表示]]', '[[高效化与部署]]']),
        ],
    },
    '点云补全': {
        'summary': '补全方向在这套材料里数量不多，但非常适合观察 Point Transformer 如何处理跨尺度特征和跨域泛化。',
        'sections': [
            ('优先阅读', ['[[DAPoinTr]]：跨域补全的主入口。', '[[CRA-PCN]]：跨分辨率 transformer 的生成式路线。']),
            ('观察到的重点', ['补全问题不仅关心几何细节恢复，还关心从一个数据域迁到另一个数据域时，序列特征是否稳定。', '如果你后续要做跨传感器或跨场景的几何恢复，补全页值得单独保留。']),
            ('关联页面', ['[[基础设施与遥感场景]]', '[[Point Transformer 主线]]']),
        ],
    },
    '3D 检测与跟踪': {
        'summary': '检测与跟踪页展示了 Point Transformer 思想如何从静态理解走向时序建模，并开始显式利用轨迹、BEV 等中间表示。',
        'sections': [
            ('优先阅读', ['[[Point-Trajectory Transformer]]：时序检测主样本。', '[[Point-BEV Fusion Tracking]]：点云和 BEV 融合的跟踪样本。', '[[TULIP]]：虽不是检测模型，但与自动驾驶 LiDAR 感知链路高度相关。']),
            ('观察到的重点', ['时序任务里，transformer 的价值更多体现在跨帧关联和跨表示融合，而不只是全局感受野。', '这条线很适合和 [[预训练与跨模态]] 放在一起看，因为 BEV、图像和轨迹都在变成 token。']),
            ('关联页面', ['[[预训练与跨模态]]', '[[表面重建与上采样]]']),
        ],
    },
    '表面重建与上采样': {
        'summary': '这一页关注如何把离散点云变得更致密、更连续，对应的是 transformer 在几何重建链路里的另一条使用方式。',
        'sections': [
            ('优先阅读', ['[[GridFormer]]：点和规则网格之间的重建桥梁。', '[[TULIP]]：LiDAR 上采样代表作。', '[[Instant-NGP]]：帮助理解高效神经表示为什么会反过来影响重建设计。']),
            ('观察到的重点', ['重建类工作往往要在规则表示和不规则表示之间来回折中，这也是 [[GridFormer]] 的核心价值。', '如果你关心建图质量或稀疏 LiDAR 的分辨率问题，这页很有用。']),
            ('关联页面', ['[[SLAM 与神经表示]]', '[[3D 检测与跟踪]]']),
        ],
    },
    '预训练与跨模态': {
        'summary': '这条线关心的是：点云数据不够大、标注不够全时，能不能借图像或通用视觉大模型的表示能力来补 3D。',
        'sections': [
            ('优先阅读', ['[[Frozen CLIP Transformer]]：最直接的 frozen foundation model 路线。', '[[Pix4Point]]：图像预训练 transformer 迁移到点云理解。', '[[Point-BEV Fusion Tracking]]：在任务层面观察跨表示融合。']),
            ('观察到的重点', ['跨模态并不一定意味着重训练大模型，很多论文更强调如何做适配器和如何构造 3D token。', '如果后续你想把 2D 和 3D 统一到一个研究方向，这页是最直接的入口。']),
            ('关联页面', ['[[Point Transformer 主线]]', '[[3D 检测与跟踪]]']),
        ],
    },
    '高效化与部署': {
        'summary': '高效化不再只是工程优化，而已经成为 Point Transformer 主线设计的一部分，包括速度、显存、线性复杂度和低功耗。',
        'sections': [
            ('优先阅读', ['[[Point Transformer V3]]：规模与吞吐。', '[[PReFormer]]：显存边界。', '[[Point Tree Transformer]]：线性复杂度。', '[[Spiking Point Transformer]]：低功耗。', '[[Instant-NGP]]：高效表示底座。']),
            ('观察到的重点', ['效率问题正在从训练快不快扩展到系统能不能落地和模型能不能部署。', '如果你的研究最后要接系统或机器人，这页的重要性不低于任务页。']),
            ('关联页面', ['[[SLAM 与神经表示]]', '[[研究路线图]]']),
        ],
    },
    'SLAM 与神经表示': {
        'summary': '这条线把点云 transformer 的想法拉回系统视角，关心的是如何把稀疏点、神经表示和实时建图与重建组合起来。',
        'sections': [
            ('优先阅读', ['[[Point-SLAM]]：系统主入口。', '[[Instant-NGP]]：高效神经表示底座。', '[[GridFormer]]：离散点到连续表面的桥梁。', '[[Point Tree Transformer]]：可作为局部配准与对齐方向的补充。']),
            ('观察到的重点', ['从这批材料看，点表示密度控制、内存效率和配准鲁棒性是最容易和 SLAM 结合的三个切口。', '如果你准备把 transformer 用到建图系统，而不是只做 benchmark，应该把这页和 [[点云配准]] 一起读。']),
            ('关联页面', ['[[点云配准]]', '[[表面重建与上采样]]']),
        ],
    },
    '基础设施与遥感场景': {
        'summary': '这页汇总了更贴近工程落地的材料，包括遥感航测、户外大场景和基础设施缺陷检测，能帮助把通用模型转成真实场景问题。',
        'sections': [
            ('优先阅读', ['[[GEPT-Net]]：盾构隧道渗漏分割。', '[[Aerial Point Transformer]]：航测点云分类。', '[[PointNAT]]：大规模场景分割。', '[[PReFormer]]：面向大场景的内存友好分割。', '[[Point Mask Transformer]]：室外场景的 mask-based 分割。']),
            ('观察到的重点', ['工程场景往往更依赖显式几何先验、结构性特征和资源约束，而不只是更深的 backbone。', '这页也很适合和 [[DAPoinTr]] 放一起看，因为跨场景泛化在工程数据里尤其关键。']),
            ('关联页面', ['[[点云语义分割]]', '[[点云分类]]', '[[点云补全]]']),
        ],
    },
}


def pick_meta(notes, key, numeric=False):
    vals = []
    for note in notes:
        value = note['meta'].get(key)
        if numeric:
            if value is not None:
                vals.append(value)
        else:
            if value:
                vals.append(value)
    if not vals:
        return None if numeric else ''
    return max(vals) if numeric else max(vals, key=lambda x: len(str(x)))


def normalize_url(url: str) -> str:
    if not url:
        return ''
    if url.startswith('http://') or url.startswith('https://'):
        return url
    if re.match(r'^10\.', url):
        return f'https://doi.org/{url}'
    return url


def has_chinese(text: str) -> bool:
    return any('\u4e00' <= ch <= '\u9fff' for ch in text)


def trim_excerpt(text: str) -> str:
    text = re.sub(r'\s+', ' ', text).strip()
    if not text:
        return ''
    if has_chinese(text):
        return text[:320] + ('...' if len(text) > 320 else '')
    sents = re.split(r'(?<=[.!?])\s+', text)
    joined = ' '.join(sents[:2]).strip()
    return joined[:420] + ('...' if len(joined) > 420 else '')


def merged_info(title: str):
    notes = notes_by_title[title]
    return {
        'title': title,
        'year': pick_meta(notes, 'year', numeric=True),
        'venue': pick_meta(notes, 'venue'),
        'ccf': pick_meta(notes, 'ccf'),
        'openalex_cited_by': pick_meta(notes, 'openalex_cited_by', numeric=True),
        'openalex': normalize_url(pick_meta(notes, 'openalex') or pick_meta(notes, 'paper_url')),
        'doi': normalize_url(pick_meta(notes, 'doi')),
        'pdf': pick_meta(notes, 'pdf'),
        'tags': sorted({tag for note in notes for tag in note['tags']}),
        'source_paths': [note['path'].relative_to(ROOT).as_posix() for note in notes],
        'source_excerpt': trim_excerpt(next((note['excerpt'] for note in notes if note['excerpt']), '')),
    }


PAGE_INFO = {}
for title, extra in PAPERS.items():
    info = merged_info(title)
    info.update(extra)
    PAGE_INFO[extra['page']] = info

GROUP_WEIGHT = {'core': 3, 'related': 2, 'foundation': 2, 'supplementary': 1}

for page_name, info in PAGE_INFO.items():
    survey_links = []
    if page_name in SURVEY_PAGES['Point Transformer 2024+ Top 20'].get('core', []) or page_name in SURVEY_PAGES['Point Transformer 2024+ Top 20'].get('related', []):
        survey_links.append('Point Transformer 2024+ Top 20')
    if page_name in SURVEY_PAGES['Point Transformer 2025+ 筛选'].get('priority', []) or page_name in SURVEY_PAGES['Point Transformer 2025+ 筛选'].get('supplementary', []):
        survey_links.append('Point Transformer 2025+ 筛选')
    info['survey_links'] = survey_links


def related_pages(page_name: str):
    current = PAGE_INFO[page_name]
    candidates = []
    for other_name, other in PAGE_INFO.items():
        if other_name == page_name:
            continue
        overlap = len(set(current['topics']) & set(other['topics']))
        if overlap == 0:
            continue
        score = (overlap, GROUP_WEIGHT.get(other['group'], 0), other.get('openalex_cited_by') or 0, other.get('year') or 0)
        candidates.append((score, other_name))
    candidates.sort(reverse=True)
    return [name for _, name in candidates[:4]]


def write_page(name: str, content: str):
    (WIKI / f'{name}.md').write_text(content.strip() + '\n', encoding='utf-8')


def source_lines(info):
    lines = []
    for path in info['source_paths']:
        rel = '../' + path.replace('\\', '/')
        label = path.split('/')[-1]
        lines.append(f'- 原始笔记：[{label}]({rel})')
    if info.get('pdf'):
        pdf_rel = '../raw/' + info['pdf'].replace('\\', '/')
        lines.append(f'- PDF：[{info["pdf"].replace("\\", "/")}]({pdf_rel})')
    if info.get('openalex'):
        lines.append(f'- OpenAlex：{info["openalex"]}')
    if info.get('doi'):
        lines.append(f'- DOI：{info["doi"]}')
    return lines


for page_name, info in PAGE_INFO.items():
    lines = [
        f'{page_name} 是一篇 {info.get("year") or "未标注年份"} 年 {info.get("venue") or "未标注 venue"} 的论文，聚焦{info["task"]}。它的关键做法是{info["innovation"]}，在当前知识库里最重要的价值是{info["why"]}。',
        '',
        '## 关键信息',
        f'- 原始标题：{info["title"]}',
        f'- 年份：{info.get("year") or "未标注"}',
        f'- Venue：{info.get("venue") or "未标注"}',
    ]
    if info.get('ccf'):
        lines.append(f'- CCF / 定位：{info["ccf"]}')
    if info.get('openalex_cited_by') is not None:
        lines.append(f'- OpenAlex 引用：{info["openalex_cited_by"]}')
    if info.get('tags'):
        lines.append(f'- 标签：{", ".join(info["tags"])}')
    lines.extend([
        '',
        '## 核心看点',
        f'- 任务定位：{info["task"]}',
        f'- 设计重点：{info["innovation"]}',
        f'- 阅读价值：{info["why"]}',
    ])
    if info.get('source_excerpt'):
        lines.extend(['', '## 原始笔记提炼', info['source_excerpt']])
    lines.extend(['', '## 相关主题'])
    for topic in info['topics'] + info.get('survey_links', []):
        lines.append(f'- [[{topic}]]')
    lines.extend(['', '## 相关论文'])
    for other in related_pages(page_name):
        lines.append(f'- [[{other}]]：{PAGE_INFO[other]["index_desc"]}')
    lines.extend(['', '## 来源'])
    lines.extend(source_lines(info))
    write_page(page_name, '\n'.join(lines))

for page_name, data in TOPIC_PAGES.items():
    lines = [data['summary']]
    for sec_name, bullets in data['sections']:
        lines.extend(['', f'## {sec_name}'])
        for bullet in bullets:
            lines.append(f'- {bullet}')
    write_page(page_name, '\n'.join(lines))

for page_name, data in SURVEY_PAGES.items():
    lines = [data['summary']]
    if 'core' in data:
        lines.extend(['', '## 核心 Point Transformer 系'])
        for p in data['core']:
            lines.append(f'- [[{p}]]：{PAGE_INFO[p]["index_desc"]}')
    if 'related' in data:
        lines.extend(['', '## 高影响力相关 Transformer'])
        for p in data['related']:
            lines.append(f'- [[{p}]]：{PAGE_INFO[p]["index_desc"]}')
    if 'priority' in data:
        lines.extend(['', '## 高优先级'])
        for p in data['priority']:
            lines.append(f'- [[{p}]]：{PAGE_INFO[p]["index_desc"]}')
    if 'supplementary' in data:
        lines.extend(['', '## 补充阅读'])
        for p in data['supplementary']:
            lines.append(f'- [[{p}]]：{PAGE_INFO[p]["index_desc"]}')
    lines.extend(['', '## 如何使用这页', '- 如果你只想先抓主线，优先看高优先级或核心列表中的前 3 到 4 篇。', '- 如果你要补任务视角，就从对应主题页返回这些论文页。', '', '## 来源', f'- [原始 README]({data["source"]})'])
    write_page(page_name, '\n'.join(lines))

index_lines = [
    '这份索引页列出当前 `wiki` 里的全部主题与论文入口，便于从总览、主题和单篇论文三个层次来回导航。',
    '',
    '## 导航与入口',
    '- [[INDEX]]：当前维基的总索引。',
    '- [[知识库总览]]：说明本库范围、结构和主要入口。',
    '- [[研究路线图]]：给出从主线到任务再到研究问题的阅读顺序。',
    '- [[Point Transformer 2024+ Top 20]]：2024 年后主线与高影响力相关论文导航。',
    '- [[Point Transformer 2025+ 筛选]]：2025 年后优先阅读名单。',
    '',
    '## 主题页',
]
for p in ['Point Transformer 主线', '点云分类', '点云语义分割', '点云配准', '点云补全', '3D 检测与跟踪', '表面重建与上采样', '预训练与跨模态', '高效化与部署', 'SLAM 与神经表示', '基础设施与遥感场景']:
    index_lines.append(f'- [[{p}]]：{TOPIC_PAGES[p]["summary"]}')
index_lines.extend(['', '## 论文页'])
for p in sorted(PAGE_INFO):
    index_lines.append(f'- [[{p}]]：{PAGE_INFO[p]["index_desc"]}')
write_page('INDEX', '\n'.join(index_lines))

print(f'Generated {len(PAGE_INFO) + len(TOPIC_PAGES) + len(SURVEY_PAGES) + 1} wiki files.')
