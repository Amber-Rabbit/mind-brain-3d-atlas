# Mind–Brain 3D Atlas · 心脑 3D 图谱

## Data Provenance & Independence Disclaimer

> **100% Independent Personal Open-Source Project · Strictly Non-Clinical**
>
> - This repository is an independent personal educational and research-visualization project created solely for academic study and interactive portfolio demonstration.
> - **Zero proprietary, employer, company, institutional, clinical, or patient data** is used anywhere in this repository, its datasets, or its demos.
> - All content is compiled exclusively from **public open-source literature, published academic benchmarks, open anatomical templates (FreeSurfer `fsaverage5`), and schematic educational coordinates**.
> - **Strictly non-clinical:** Not intended for medical diagnosis, treatment, or clinical decision-making.
>
> **Public Data & Reference Sources:**
> - Planum Atlas (visual & structural inspiration): https://planumatlas.com/
> - Crossref Public DOI Registry (all 24 peer-reviewed citations verified): https://www.crossref.org/
> - FreeSurfer `fsaverage5` open educational cortical surface template

**Interactive 3D psychology & psychiatry brain-circuit explorer** · **心理学与精神医学脑环路交互式 3D 探索**

A personal project by **Amber Hu** ([@Amber-Rabbit](https://github.com/Amber-Rabbit)). This repository holds a clean, bilingual (English / 中文) dataset — 6 functional brain systems, 12 canonical mind–brain regions, 4 white-matter pathways and 3 guided tours — designed to drive a Three.js / WebGL 3D brain explorer on Amber's personal website.

本仓库是 **Amber Hu** 的个人项目，提供一份干净的中英双语数据集：6 个功能脑系统、12 个经典心脑脑区、4 条白质通路与 3 条导览路径，用于驱动个人网站上基于 Three.js / WebGL 的 3D 大脑交互探索器。

## Inspiration & Attribution · 灵感与署名

Conceptually inspired by **[Planum Atlas](https://planumatlas.com/)**, created by **Joshua Duquette** — a free, public 3D human brain atlas built from a single brain's MRI, in which cortical and deep parcellations, white-matter tracts and published findings are aligned in one view, with sourced evidence shown when a region is selected.

本项目在概念上受 **Joshua Duquette** 创建的 **[Planum Atlas](https://planumatlas.com/)** 启发——一个基于同一大脑 MRI 构建的免费公开 3D 人脑图谱，将皮层与深部脑区分区、白质纤维束和已发表研究对齐在同一视图中，选中脑区即可查看有出处的研究证据。

This is an independent personal adaptation focused on psychology and psychiatry. It does not reuse Planum Atlas data, code or imagery, and is not affiliated with or endorsed by Planum Atlas.

本项目是聚焦心理学与精神医学的独立个人改编，未复用 Planum Atlas 的数据、代码或图像，与 Planum Atlas 无隶属或背书关系。

## ⚠️ Disclaimer · 免责声明

**For education and research only. Not for clinical use, diagnosis, treatment or medical decision-making.** Region functions are simplified summaries of group-level research; brain–behaviour relationships are probabilistic, and no single region "is" one mental function.

**仅供教育与科研学习使用，不可用于临床、诊断、治疗或医疗决策。** 脑区功能是对群体层面研究的简化概括；脑与行为的关系是概率性的，没有任何一个脑区单独“负责”某种心理功能。

If you are in crisis in Canada or the US, call or text **9-8-8**. For emergencies call **9-1-1**.
如在加拿大或美国遇到心理危机，请拨打或短信 **9-8-8**；紧急情况请拨打 **9-1-1**。

## Contents · 目录结构

```
mind-brain-3d-atlas/
├── data/
│   └── mind-brain-3d-atlas.json   # bilingual dataset · 双语数据集
├── scripts/
│   ├── build_atlas.py             # reproducible generator · 可复现生成脚本
│   └── validate_atlas.py          # strict validator · 严格校验脚本
├── LICENSE                        # MIT
└── README.md
```

## Dataset overview · 数据集概览

### Systems · 功能系统 (Digital Jiangnan palette · 数字江南配色)

| id | English | 中文 | Colour |
|---|---|---|---|
| `executive_control` | Executive & Cognitive Control | 执行与认知控制 | `#1E3F44` deep canal teal · 深运河青 |
| `affective_salience` | Affective & Salience | 情绪与显著性 | `#B03A2E` kohaku vermilion · 朱红 |
| `memory_dmn` | Memory & Self-Referential (DMN) | 记忆与自我参照（默认模式网络） | `#9E7D3E` antique gold · 古金 |
| `interoception_empathy` | Interoception & Empathy | 内感受与共情 | `#2E6F73` jade teal · 玉青 |
| `reward_motivation` | Reward & Motivation | 奖赏与动机 | `#C86D44` terracotta · 陶土橙 |
| `language_perception` | Language & Perception | 语言与知觉 | `#3C5E7A` slate indigo-blue · 黛蓝 |

Tract colours · 通路颜色: Uncinate `#7D6340` warm bronze · Cingulum `#4F7A5A` pine celadon · Arcuate `#3C5E7A` · Corpus callosum `#9E7D3E`. No purple or violet is used anywhere. 全库不使用任何紫色/紫罗兰色。

### Regions · 脑区 (12)

| id | Region | 脑区 | System | Depth |
|---|---|---|---|---|
| `dlpfc` | Dorsolateral Prefrontal Cortex | 背外侧前额叶皮层 | executive_control | cortical |
| `vmpfc` | Ventromedial Prefrontal Cortex | 腹内侧前额叶皮层 | reward_motivation | cortical |
| `amygdala` | Amygdala | 杏仁核 | affective_salience | subcortical |
| `hippocampus` | Hippocampus | 海马体 | memory_dmn | subcortical |
| `acc` | Anterior Cingulate Cortex | 前扣带回皮层 | executive_control | cortical |
| `anterior_insula` | Anterior Insula | 前脑岛 | interoception_empathy | cortical |
| `pcc_precuneus` | Posterior Cingulate / Precuneus | 后扣带回 / 楔前叶 | memory_dmn | cortical |
| `ventral_striatum` | Ventral Striatum / Nucleus Accumbens | 腹侧纹状体 / 伏隔核 | reward_motivation | subcortical |
| `broca_ifg` | Broca's Area (IFG) | 布罗卡区（额下回） | language_perception | cortical |
| `wernicke_pstg` | Wernicke's Area (pSTG) | 韦尼克区（颞上回后部） | language_perception | cortical |
| `v1` | Primary Visual Cortex | 初级视觉皮层 | language_perception | cortical |
| `cerebellum` | Cerebellum | 小脑 | executive_control | subcortical |

### White-matter tracts · 白质通路 (4)

| id | Tract | 通路 | From → To |
|---|---|---|---|
| `uncinate_fasciculus` | Uncinate Fasciculus | 钩束 | vmPFC → Amygdala |
| `cingulum_bundle` | Cingulum Bundle | 扣带束 | ACC → Hippocampus |
| `arcuate_fasciculus` | Arcuate Fasciculus | 弓状束 | Wernicke's → Broca's |
| `corpus_callosum` | Corpus Callosum | 胼胝体 | ACC ↔ PCC (interhemispheric bridge · 半球间桥梁) |

### Guided tours · 导览路径 (3)

1. **Emotion & Regulation Circuit · 情绪与调节环路** — Amygdala → Anterior Insula → ACC → dlPFC → vmPFC
2. **Memory & Self-Reflection (DMN) · 记忆与自我反思** — Hippocampus → PCC / Precuneus → vmPFC → dlPFC
3. **Language & Meaning Pathway · 语言与意义通路** — V1 → Wernicke's → Broca's (via arcuate fasciculus) → Cerebellum

## Schema · 数据模式

```jsonc
{
  "metadata": {
    "title_en", "title_zh", "license": "MIT",
    "inspiration": { "name": "Planum Atlas", "creator": "Joshua Duquette", "url", "credit_en", "credit_zh" },
    "disclaimer_en", "disclaimer_zh",
    "coordinate_system": { "mni_approx", "pos_3d", "brain_shell": { "rx": 1.0, "ry": 0.82, "rz": 1.22 } },
    "parcellation_sources": [ ... ]
  },
  "systems": [ { "id", "name_en", "name_zh", "color", "color_name_en", "color_name_zh", "description_en", "description_zh" } ],
  "regions": [ {
    "id", "name_en", "name_zh", "system_id",
    "hemisphere": "bilateral | left-dominant",
    "depth": "cortical | subcortical",
    "parcellations": { "destrieux": [], "hcp_mmp": [], "subcortical": [] },
    "mni_approx": [x, y, z],   // MNI152 mm, +x right, +y anterior, +z superior
    "pos_3d": [X, Y, Z],       // normalised viewer coords, +X right, +Y superior, +Z anterior
    "summary_en", "summary_zh",
    "koi_concepts": [ ... ],
    "evidence": [ { "title", "authors", "year", "journal", "doi", "url", "evidence_type", "finding_en", "finding_zh" } ]
  } ],
  "tracts": [ { "id", "name_en", "name_zh", "from_region", "to_region", "control_points": [[X,Y,Z], ...], "color", "role_en", "role_zh" } ],
  "guided_tours": [ { "id", "name_en", "name_zh", "description_en", "description_zh",
                      "steps": [ { "region_id", "via_tract"?, "caption_en", "caption_zh" } ] } ]
}
```

### Coordinates · 坐标系

- `mni_approx`: approximate MNI152 millimetre coordinates. For bilateral regions the **left**-hemisphere centre is given; mirror `x` to get the right hemisphere. · 近似 MNI152 毫米坐标；双侧脑区给出左半球中心，右半球取 `x` 的相反数。
- `pos_3d`: `X = mni_x / 78`, `Y = mni_z / 72`, `Z = mni_y / 112` (Three.js Y-up). Every region and tract control point lies inside the bilateral brain-shell ellipsoid `rx=1.0, ry=0.82, rz=1.22`. · 归一化视图坐标，所有脑区与通路控制点均位于双侧脑壳椭球内。
- Tract `control_points` are ordered waypoints for a smooth `CatmullRomCurve3` / Bézier curve. For the uncinate, cingulum and arcuate fasciculi they trace the **left** tract; mirror `X` for the right side. · 通路控制点用于生成平滑曲线；钩束、扣带束与弓状束为左侧路径，右侧镜像 `X`。

### Parcellations · 脑区分区

Cortical labels come from the **Destrieux** atlas (Destrieux et al., 2010, *NeuroImage*, [doi:10.1016/j.neuroimage.2010.06.010](https://doi.org/10.1016/j.neuroimage.2010.06.010)) and **HCP-MMP1.0** (Glasser et al., 2016, *Nature*, [doi:10.1038/nature18933](https://doi.org/10.1038/nature18933)). The amygdala, hippocampus, nucleus accumbens and cerebellum are not part of these cortical parcellations, so FreeSurfer `aseg` subcortical labels are given instead. Label assignments are approximate functional groupings, not one-to-one anatomical definitions.

皮层标签来自 Destrieux 图谱与 HCP-MMP1.0；杏仁核、海马体、伏隔核与小脑不属于这些皮层分区，因此改用 FreeSurfer `aseg` 皮层下标签。标签对应为近似的功能归组，并非严格的一对一解剖定义。

## Evidence policy · 文献政策

Each region cites 2 real, published landmark studies, reviews or meta-analyses (24 in total). Every DOI was checked against **Crossref** (and PubMed where Crossref's author list was incomplete). Findings are paraphrased summaries, not quotations.

每个脑区引用 2 篇真实发表的里程碑研究、综述或元分析（共 24 篇）。所有 DOI 均经 **Crossref** 核对（Crossref 作者列表不全时辅以 PubMed）。研究发现为转述概括，并非原文引用。

## Reproduce & validate · 复现与校验

```bash
python3 scripts/build_atlas.py              # regenerate data/mind-brain-3d-atlas.json
python3 scripts/validate_atlas.py           # offline structural checks
python3 scripts/validate_atlas.py --online  # also verify every DOI against Crossref
```

The validator checks counts (6 systems / 12 regions / 4 tracts / 3 tours), required and bilingual fields, system and region references, tract endpoints, brain-shell bounds, `pos_3d` ↔ `mni_approx` consistency and anatomical sign conventions, citation completeness and DOI format, palette validity, zero purple/violet colours, and exits `0` only when everything passes.

校验脚本检查数量、必填与双语字段、系统与脑区引用、通路端点、脑壳边界、坐标一致性与解剖方向、文献完整性与 DOI 格式、配色合法性以及零紫色，全部通过才返回 `0`。

## Use in a web app · 在网页中使用

```js
const atlas = await fetch(
  "https://raw.githubusercontent.com/Amber-Rabbit/mind-brain-3d-atlas/main/data/mind-brain-3d-atlas.json"
).then(r => r.json());
```

## License · 许可

[MIT](LICENSE) © 2026 Amber Hu. Cited publications remain the property of their respective authors and publishers.
