#!/usr/bin/env python3
"""Reproducible generator for data/mind-brain-3d-atlas.json.

Mind–Brain 3D Atlas — Amber Hu's personal bilingual 3D psychology & psychiatry
brain-circuit explorer, conceptually inspired by Joshua Duquette's Planum Atlas
(https://planumatlas.com/).

Run:  python3 scripts/build_atlas.py
Then: python3 scripts/validate_atlas.py
"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "data", "mind-brain-3d-atlas.json")

# ---------------------------------------------------------------------------
# Coordinate frame
# ---------------------------------------------------------------------------
# MNI152 approximate centres in mm: +x = right, +y = anterior, +z = superior.
# Viewer frame (Three.js, Y-up): +X = right, +Y = superior, +Z = anterior.
# Normalisation scales chosen so every region sits inside the bilateral brain
# shell ellipsoid with semi-axes rx=1.0 (L-R), ry=0.82 (I-S), rz=1.22 (P-A).
SHELL = {"rx": 1.0, "ry": 0.82, "rz": 1.22}
SCALE = {"x": 78.0, "y": 72.0, "z": 112.0}


def mni_to_pos3d(mni):
    x, y, z = mni
    return [round(x / SCALE["x"], 4), round(z / SCALE["y"], 4), round(y / SCALE["z"], 4)]


def shell_radius(p):
    return math.sqrt((p[0] / SHELL["rx"]) ** 2 + (p[1] / SHELL["ry"]) ** 2 + (p[2] / SHELL["rz"]) ** 2)


def doi(d):
    return "https://doi.org/" + d


# ---------------------------------------------------------------------------
# Metadata
# ---------------------------------------------------------------------------
METADATA = {
    "id": "mind-brain-3d-atlas",
    "title_en": "Mind–Brain 3D Atlas — Interactive Psychology & Psychiatry Brain-Circuit Explorer",
    "title_zh": "心脑 3D 图谱 — 心理学与精神医学脑环路交互探索",
    "subtitle_en": "Twelve canonical mind–brain regions, four white-matter pathways and three guided tours, with sourced evidence on click.",
    "subtitle_zh": "十二个经典心脑脑区、四条白质通路与三条导览路径，点击即可查看有出处的研究证据。",
    "version": "1.0.0",
    "created": "2026-12-23",
    "author": "Amber Hu",
    "github": "https://github.com/Amber-Rabbit/mind-brain-3d-atlas",
    "license": "MIT",
    "languages": ["en", "zh"],
    "inspiration": {
        "name": "Planum Atlas",
        "creator": "Joshua Duquette",
        "url": "https://planumatlas.com/",
        "credit_en": "Conceptually inspired by Planum Atlas, created by Joshua Duquette (https://planumatlas.com/): a free, public 3D human brain atlas built from a single brain's MRI, in which cortical and deep parcellations, white-matter tracts and published findings are aligned in one view, with sourced evidence shown when a region is selected. This project is an independent personal adaptation focused on psychology and psychiatry; it does not reuse Planum Atlas data, code or imagery, and is not affiliated with or endorsed by Planum Atlas.",
        "credit_zh": "概念上受 Joshua Duquette 创建的 Planum Atlas（https://planumatlas.com/）启发：这是一个基于同一大脑 MRI 构建的免费公开 3D 人脑图谱，将皮层与深部脑区分区、白质纤维束与已发表研究对齐在同一视图中，选中脑区即可查看有出处的研究证据。本项目是聚焦心理学与精神医学的独立个人改编，未复用 Planum Atlas 的数据、代码或图像，也与 Planum Atlas 无隶属或背书关系。",
    },
    "disclaimer_en": "For education and research only. Not for clinical use, diagnosis, treatment or medical decision-making. Region functions are simplified summaries of group-level research; brain–behaviour mappings are probabilistic, and no region 'is' a single mental function. If you are in crisis in Canada or the US, call or text 9-8-8; for emergencies call 9-1-1.",
    "disclaimer_zh": "仅供教育与科研学习使用，不可用于临床、诊断、治疗或医疗决策。脑区功能是对群体层面研究的简化概括；脑与行为的对应是概率性的，没有任何一个脑区单独“负责”某种心理功能。如在加拿大或美国遇到心理危机，请拨打或短信 9-8-8；紧急情况请拨打 9-1-1。",
    "evidence_policy_en": "Every citation was checked against Crossref (and PubMed where Crossref author lists were incomplete). Findings are paraphrased summaries, not quotations.",
    "evidence_policy_zh": "每条文献均已通过 Crossref 核对（Crossref 作者列表不全时辅以 PubMed 核对）。研究发现为转述概括，并非原文引用。",
    "coordinate_system": {
        "mni_approx": "Approximate MNI152 millimetre coordinates [x, y, z]; +x right, +y anterior, +z superior. For bilateral regions the left-hemisphere centre is given; mirror x for the right hemisphere.",
        "pos_3d": "Normalised viewer coordinates [X, Y, Z] for Three.js (Y-up): +X right, +Y superior, +Z anterior. X = mni_x/78, Y = mni_z/72, Z = mni_y/112.",
        "brain_shell": {"type": "ellipsoid", "rx": SHELL["rx"], "ry": SHELL["ry"], "rz": SHELL["rz"],
                        "note": "All region positions and tract control points lie inside this bilateral brain shell."},
    },
    "parcellation_sources": [
        {"name": "Destrieux atlas (FreeSurfer aparc.a2009s)", "reference": "Destrieux C, Fischl B, Dale A, Halgren E. Automatic parcellation of human cortical gyri and sulci using standard anatomical nomenclature. NeuroImage. 2010;52(1):1-15.", "doi": "10.1016/j.neuroimage.2010.06.010"},
        {"name": "HCP-MMP1.0", "reference": "Glasser MF, Coalson TS, Robinson EC, et al. A multi-modal parcellation of human cerebral cortex. Nature. 2016;536(7615):171-178.", "doi": "10.1038/nature18933"},
        {"name": "FreeSurfer aseg (subcortical segmentation)", "reference": "Used for amygdala, hippocampus, nucleus accumbens and cerebellum, which are not part of the cortical Destrieux / HCP-MMP parcellations."},
    ],
}

# ---------------------------------------------------------------------------
# Systems (Digital Jiangnan palette — no purple/violet)
# ---------------------------------------------------------------------------
SYSTEMS = [
    {"id": "executive_control", "name_en": "Executive & Cognitive Control", "name_zh": "执行与认知控制",
     "color": "#1E3F44", "color_name_en": "Deep canal teal", "color_name_zh": "深运河青",
     "description_en": "Goal maintenance, working memory, conflict monitoring and top-down regulation.",
     "description_zh": "目标维持、工作记忆、冲突监控与自上而下的调节。"},
    {"id": "affective_salience", "name_en": "Affective & Salience", "name_zh": "情绪与显著性",
     "color": "#B03A2E", "color_name_en": "Kohaku vermilion", "color_name_zh": "朱红",
     "description_en": "Detection and evaluation of emotionally significant stimuli, especially threat and fear learning.",
     "description_zh": "对情绪意义刺激的检测与评估，尤其是威胁与恐惧学习。"},
    {"id": "memory_dmn", "name_en": "Memory & Self-Referential (DMN)", "name_zh": "记忆与自我参照（默认模式网络）",
     "color": "#9E7D3E", "color_name_en": "Antique gold", "color_name_zh": "古金",
     "description_en": "Episodic memory, autobiographical recall, mind-wandering and self-reflection.",
     "description_zh": "情景记忆、自传体回忆、走神与自我反思。"},
    {"id": "interoception_empathy", "name_en": "Interoception & Empathy", "name_zh": "内感受与共情",
     "color": "#2E6F73", "color_name_en": "Jade teal", "color_name_zh": "玉青",
     "description_en": "Sensing internal bodily states and integrating them into feeling and social awareness.",
     "description_zh": "感知身体内部状态，并将其整合进感受与社会觉察。"},
    {"id": "reward_motivation", "name_en": "Reward & Motivation", "name_zh": "奖赏与动机",
     "color": "#C86D44", "color_name_en": "Terracotta", "color_name_zh": "陶土橙",
     "description_en": "Reward anticipation, valuation and motivated behaviour.",
     "description_zh": "奖赏预期、价值评估与动机行为。"},
    {"id": "language_perception", "name_en": "Language & Perception", "name_zh": "语言与知觉",
     "color": "#3C5E7A", "color_name_en": "Slate indigo-blue", "color_name_zh": "黛蓝",
     "description_en": "Speech production and comprehension, meaning, and early visual perception.",
     "description_zh": "言语产生与理解、语义加工与早期视觉知觉。"},
]

TRACT_COLORS = {
    "uncinate_fasciculus": "#7D6340",   # warm bronze
    "cingulum_bundle": "#4F7A5A",       # pine celadon
    "arcuate_fasciculus": "#3C5E7A",    # slate indigo-blue
    "corpus_callosum": "#9E7D3E",       # antique gold
}

# ---------------------------------------------------------------------------
# Regions
# ---------------------------------------------------------------------------
REGIONS = [
    {
        "id": "dlpfc",
        "name_en": "Dorsolateral Prefrontal Cortex (dlPFC)",
        "name_zh": "背外侧前额叶皮层（dlPFC）",
        "system_id": "executive_control",
        "hemisphere": "bilateral",
        "depth": "cortical",
        "parcellations": {"destrieux": ["G_front_middle", "S_front_middle"],
                          "hcp_mmp": ["46", "9-46d", "a9-46v", "p9-46v"],
                          "subcortical": []},
        "mni_approx": [-42, 32, 30],
        "summary_en": "A hub for executive control: it keeps goals and rules online, supports working memory, and exerts top-down regulation over emotion-related regions.",
        "summary_zh": "执行控制的核心枢纽：在线维持目标与规则，支持工作记忆，并对情绪相关脑区施加自上而下的调节。",
        "koi_concepts": ["Working Memory", "Executive Function", "Cognitive Reappraisal", "Cognitive Control"],
        "evidence": [
            {"title": "An Integrative Theory of Prefrontal Cortex Function", "authors": "Miller EK, Cohen JD", "year": 2001,
             "journal": "Annual Review of Neuroscience", "doi": "10.1146/annurev.neuro.24.1.167", "evidence_type": "Theoretical Review",
             "finding_en": "Proposes that the prefrontal cortex maintains activity patterns that represent goals and the rules to achieve them, sending top-down bias signals that guide behaviour along task-relevant pathways.",
             "finding_zh": "提出前额叶皮层通过维持表征目标及其实现规则的活动模式，发出自上而下的偏向信号，引导行为沿着与任务相关的通路进行。"},
            {"title": "Modelling neural correlates of working memory: A coordinate-based meta-analysis", "authors": "Rottschy C, Langner R, Dogan I, et al.", "year": 2012,
             "journal": "NeuroImage", "doi": "10.1016/j.neuroimage.2011.11.050", "evidence_type": "Imaging Meta-Analysis",
             "finding_en": "Coordinate-based meta-analysis of 189 working-memory experiments found consistent convergence in a fronto-parietal network including the dorsolateral prefrontal cortex across verbal and non-verbal tasks.",
             "finding_zh": "对 189 项工作记忆实验的坐标元分析发现，无论言语还是非言语任务，包括背外侧前额叶在内的额顶网络都呈现稳定的激活汇聚。"},
        ],
    },
    {
        "id": "vmpfc",
        "name_en": "Ventromedial Prefrontal Cortex (vmPFC)",
        "name_zh": "腹内侧前额叶皮层（vmPFC）",
        "system_id": "reward_motivation",
        "hemisphere": "bilateral",
        "depth": "cortical",
        "parcellations": {"destrieux": ["G_rectus", "G_subcallosal", "G_orbital"],
                          "hcp_mmp": ["10r", "10v", "p32", "s32", "25"],
                          "subcortical": []},
        "mni_approx": [-4, 46, -12],
        "summary_en": "Integrates affective and value signals to guide decisions, represents subjective value, and helps regulate fear through connections with the amygdala.",
        "summary_zh": "整合情绪与价值信号以指导决策，表征主观价值，并通过与杏仁核的连接帮助调节恐惧。",
        "koi_concepts": ["Decision Making", "Subjective Value", "Somatic Marker Hypothesis", "Affective Meaning"],
        "evidence": [
            {"title": "Deciding Advantageously Before Knowing the Advantageous Strategy", "authors": "Bechara A, Damasio H, Tranel D, Damasio AR", "year": 1997,
             "journal": "Science", "doi": "10.1126/science.275.5304.1293", "evidence_type": "Lesion Study",
             "finding_en": "In the Iowa Gambling Task, patients with ventromedial prefrontal damage kept choosing from disadvantageous decks, and unlike controls they did not develop anticipatory skin-conductance responses before risky choices.",
             "finding_zh": "在爱荷华赌博任务中，腹内侧前额叶损伤患者持续选择不利牌堆，且与对照组不同，他们在冒险选择前没有出现预期性皮肤电反应。"},
            {"title": "Ventromedial prefrontal-subcortical systems and the generation of affective meaning", "authors": "Roy M, Shohamy D, Wager TD", "year": 2012,
             "journal": "Trends in Cognitive Sciences", "doi": "10.1016/j.tics.2012.01.005", "evidence_type": "Review",
             "finding_en": "Reviews evidence that vmPFC subregions form distinguishable networks with subcortical affective systems and proposes that the vmPFC helps generate affective meaning by linking concepts with visceral and physiological states.",
             "finding_zh": "综述表明 vmPFC 各亚区与皮层下情绪系统形成可区分的网络，并提出 vmPFC 通过将概念与内脏及生理状态相联系来生成情绪意义。"},
        ],
    },
    {
        "id": "amygdala",
        "name_en": "Amygdala",
        "name_zh": "杏仁核",
        "system_id": "affective_salience",
        "hemisphere": "bilateral",
        "depth": "subcortical",
        "parcellations": {"destrieux": [], "hcp_mmp": [],
                          "subcortical": ["Left-Amygdala", "Right-Amygdala"],
                          "note": "Subcortical; not included in the cortical Destrieux or HCP-MMP parcellations. FreeSurfer aseg labels given."},
        "mni_approx": [-24, -4, -18],
        "summary_en": "Detects emotionally salient and threatening cues and is central to fear learning and the formation of emotional memories.",
        "summary_zh": "检测具有情绪显著性与威胁性的线索，在恐惧学习与情绪记忆形成中起核心作用。",
        "koi_concepts": ["Fear Conditioning", "Emotional Salience", "Threat Detection", "Emotional Memory"],
        "evidence": [
            {"title": "Contributions of the Amygdala to Emotion Processing: From Animal Models to Human Behavior", "authors": "Phelps EA, LeDoux JE", "year": 2005,
             "journal": "Neuron", "doi": "10.1016/j.neuron.2005.09.025", "evidence_type": "Review",
             "finding_en": "Reviews how animal models of amygdala-dependent fear conditioning have informed human research on emotional learning, memory and attention.",
             "finding_zh": "综述依赖杏仁核的恐惧条件化动物模型如何推动了人类情绪学习、记忆与注意研究。"},
            {"title": "Predictors of amygdala activation during the processing of emotional stimuli: A meta-analysis of 385 PET and fMRI studies", "authors": "Costafreda SG, Brammer MJ, David AS, Fu CHY", "year": 2008,
             "journal": "Brain Research Reviews", "doi": "10.1016/j.brainresrev.2007.10.012", "evidence_type": "Imaging Meta-Analysis",
             "finding_en": "Meta-analysis of 385 imaging studies found the amygdala responds preferentially to emotional rather than neutral stimuli, with the strongest probability of activation for fear and disgust.",
             "finding_zh": "对 385 项影像研究的元分析发现，杏仁核对情绪刺激的反应强于中性刺激，其中恐惧与厌恶刺激引发激活的概率最高。"},
        ],
    },
    {
        "id": "hippocampus",
        "name_en": "Hippocampus",
        "name_zh": "海马体",
        "system_id": "memory_dmn",
        "hemisphere": "bilateral",
        "depth": "subcortical",
        "parcellations": {"destrieux": [], "hcp_mmp": [],
                          "subcortical": ["Left-Hippocampus", "Right-Hippocampus"],
                          "note": "Subcortical (medial temporal lobe); FreeSurfer aseg labels given."},
        "mni_approx": [-28, -22, -14],
        "summary_en": "Essential for forming new episodic memories and for spatial and relational memory; links events to their context.",
        "summary_zh": "对新情景记忆的形成以及空间与关系记忆至关重要，将事件与其情境联系起来。",
        "koi_concepts": ["Episodic Memory", "Anterograde Amnesia", "Spatial Memory", "Autobiographical Memory"],
        "evidence": [
            {"title": "Loss of recent memory after bilateral hippocampal lesions", "authors": "Scoville WB, Milner B", "year": 1957,
             "journal": "Journal of Neurology, Neurosurgery & Psychiatry", "doi": "10.1136/jnnp.20.1.11", "evidence_type": "Lesion Study",
             "finding_en": "Landmark report that bilateral medial temporal-lobe resection including the hippocampus (patient H.M.) produced severe anterograde amnesia, establishing the medial temporal lobe's role in forming new memories.",
             "finding_zh": "里程碑式报告：包括海马体在内的双侧内侧颞叶切除（患者 H.M.）导致严重的顺行性遗忘，确立了内侧颞叶在形成新记忆中的作用。"},
            {"title": "The Human Hippocampus and Spatial and Episodic Memory", "authors": "Burgess N, Maguire EA, O'Keefe J", "year": 2002,
             "journal": "Neuron", "doi": "10.1016/S0896-6273(02)00830-9", "evidence_type": "Review",
             "finding_en": "Reviews evidence that the human hippocampus supports both spatial navigation and episodic memory, proposing that it binds together the elements of an experience within a spatial framework.",
             "finding_zh": "综述表明人类海马体同时支持空间导航与情景记忆，并提出它在空间框架中将一段经历的各个要素绑定在一起。"},
        ],
    },
    {
        "id": "acc",
        "name_en": "Anterior Cingulate Cortex (ACC)",
        "name_zh": "前扣带回皮层（ACC）",
        "system_id": "executive_control",
        "hemisphere": "bilateral",
        "depth": "cortical",
        "parcellations": {"destrieux": ["G_and_S_cingul-Ant", "G_and_S_cingul-Mid-Ant"],
                          "hcp_mmp": ["a24", "p24", "d32", "p32", "a32pr"],
                          "subcortical": []},
        "mni_approx": [-4, 30, 26],
        "summary_en": "Monitors conflict between competing responses and integrates cognitive and emotional information to signal when more control is needed.",
        "summary_zh": "监控相互竞争反应之间的冲突，整合认知与情绪信息，在需要更多控制时发出信号。",
        "koi_concepts": ["Conflict Monitoring", "Error Detection", "Cognitive Control", "Emotion–Cognition Interaction"],
        "evidence": [
            {"title": "Conflict monitoring and cognitive control", "authors": "Botvinick MM, Braver TS, Barch DM, Carter CS, Cohen JD", "year": 2001,
             "journal": "Psychological Review", "doi": "10.1037/0033-295X.108.3.624", "evidence_type": "Computational Theory",
             "finding_en": "Proposes that the anterior cingulate cortex detects conflict between competing responses and signals the dorsolateral prefrontal cortex to increase cognitive control.",
             "finding_zh": "提出前扣带回皮层检测相互竞争反应之间的冲突，并向背外侧前额叶发出信号以加强认知控制。"},
            {"title": "Cognitive and emotional influences in anterior cingulate cortex", "authors": "Bush G, Luu P, Posner MI", "year": 2000,
             "journal": "Trends in Cognitive Sciences", "doi": "10.1016/S1364-6613(00)01483-2", "evidence_type": "Review",
             "finding_en": "Reviews evidence for a dorsal cognitive division and a rostral–ventral affective division of the anterior cingulate cortex, which show reciprocal suppression during cognitive versus emotional tasks.",
             "finding_zh": "综述前扣带回皮层背侧认知分区与喙侧–腹侧情绪分区的证据，二者在认知任务与情绪任务中呈交互抑制。"},
        ],
    },
    {
        "id": "anterior_insula",
        "name_en": "Anterior Insula",
        "name_zh": "前脑岛",
        "system_id": "interoception_empathy",
        "hemisphere": "bilateral",
        "depth": "cortical",
        "parcellations": {"destrieux": ["G_insular_short"],
                          "hcp_mmp": ["AVI", "AAIC", "MI", "FOP5"],
                          "subcortical": []},
        "mni_approx": [-36, 18, 2],
        "summary_en": "Represents internal bodily states (interoception), contributes to subjective feeling and empathy, and acts as a salience-network hub that switches between brain networks.",
        "summary_zh": "表征身体内部状态（内感受），参与主观感受与共情，并作为显著性网络枢纽在不同脑网络之间切换。",
        "koi_concepts": ["Interoception", "Emotional Awareness", "Empathy", "Salience Network"],
        "evidence": [
            {"title": "How do you feel — now? The anterior insula and human awareness", "authors": "Craig AD", "year": 2009,
             "journal": "Nature Reviews Neuroscience", "doi": "10.1038/nrn2555", "evidence_type": "Review",
             "finding_en": "Proposes that the anterior insula integrates interoceptive signals about the body's physiological condition into a subjective representation of the 'feeling self' at each moment.",
             "finding_zh": "提出前脑岛将关于身体生理状况的内感受信号整合为每一刻“感受自我”的主观表征。"},
            {"title": "Saliency, switching, attention and control: a network model of insula function", "authors": "Menon V, Uddin LQ", "year": 2010,
             "journal": "Brain Structure and Function", "doi": "10.1007/s00429-010-0262-0", "evidence_type": "Network Model / Review",
             "finding_en": "Proposes that the anterior insula is a key node of a salience network that detects salient events and initiates switching between the default mode network and the central executive network.",
             "finding_zh": "提出前脑岛是显著性网络的关键节点，该网络检测显著事件，并启动默认模式网络与中央执行网络之间的切换。"},
        ],
    },
    {
        "id": "pcc_precuneus",
        "name_en": "Posterior Cingulate Cortex / Precuneus (PCC)",
        "name_zh": "后扣带回皮层 / 楔前叶（PCC）",
        "system_id": "memory_dmn",
        "hemisphere": "bilateral",
        "depth": "cortical",
        "parcellations": {"destrieux": ["G_cingul-Post-dorsal", "G_cingul-Post-ventral", "G_precuneus"],
                          "hcp_mmp": ["31pv", "31pd", "d23ab", "v23ab", "7m"],
                          "subcortical": []},
        "mni_approx": [-4, -52, 28],
        "summary_en": "A core hub of the default mode network, active during rest, autobiographical memory, self-referential thought and imagining the future.",
        "summary_zh": "默认模式网络的核心枢纽，在静息、自传体记忆、自我参照思维与想象未来时活跃。",
        "koi_concepts": ["Default Mode Network", "Self-Referential Processing", "Autobiographical Memory", "Mind-Wandering"],
        "evidence": [
            {"title": "A default mode of brain function", "authors": "Raichle ME, MacLeod AM, Snyder AZ, Powers WJ, Gusnard DA, Shulman GL", "year": 2001,
             "journal": "Proceedings of the National Academy of Sciences", "doi": "10.1073/pnas.98.2.676", "evidence_type": "Neuroimaging Landmark",
             "finding_en": "Identified a default mode of brain function: medial regions including the posterior cingulate cortex and precuneus are consistently active at rest and decrease their activity during goal-directed tasks.",
             "finding_zh": "提出大脑的默认模式：包括后扣带回与楔前叶在内的内侧脑区在静息时持续活跃，在目标导向任务中活动降低。"},
            {"title": "The Brain's Default Network: Anatomy, Function, and Relevance to Disease", "authors": "Buckner RL, Andrews-Hanna JR, Schacter DL", "year": 2008,
             "journal": "Annals of the New York Academy of Sciences", "doi": "10.1196/annals.1440.011", "evidence_type": "Review",
             "finding_en": "Describes the default network, with the posterior cingulate cortex as a central hub, and links it to internally directed cognition such as remembering the past, thinking about the future and self-referential thought.",
             "finding_zh": "描述了以后扣带回为中心枢纽的默认网络，并将其与回忆过去、思考未来和自我参照思维等内向认知联系起来。"},
        ],
    },
    {
        "id": "ventral_striatum",
        "name_en": "Ventral Striatum / Nucleus Accumbens",
        "name_zh": "腹侧纹状体 / 伏隔核",
        "system_id": "reward_motivation",
        "hemisphere": "bilateral",
        "depth": "subcortical",
        "parcellations": {"destrieux": [], "hcp_mmp": [],
                          "subcortical": ["Left-Accumbens-area", "Right-Accumbens-area"],
                          "note": "Subcortical; FreeSurfer aseg labels given."},
        "mni_approx": [-10, 12, -7],
        "summary_en": "A key node of the reward circuit that responds to reward anticipation and helps translate motivation into action.",
        "summary_zh": "奖赏环路的关键节点，对奖赏预期作出反应，并帮助将动机转化为行动。",
        "koi_concepts": ["Reward Anticipation", "Motivation", "Reinforcement Learning", "Anhedonia"],
        "evidence": [
            {"title": "Anticipation of Increasing Monetary Reward Selectively Recruits Nucleus Accumbens", "authors": "Knutson B, Adams CM, Fong GW, Hommer D", "year": 2001,
             "journal": "Journal of Neuroscience", "doi": "10.1523/JNEUROSCI.21-16-j0002.2001", "evidence_type": "Neuroimaging Landmark",
             "finding_en": "Using a monetary incentive delay task, fMRI showed that the nucleus accumbens was selectively recruited when participants anticipated increasing monetary rewards.",
             "finding_zh": "利用金钱激励延迟任务，fMRI 显示当参与者预期不断增加的金钱奖赏时，伏隔核被选择性激活。"},
            {"title": "The Reward Circuit: Linking Primate Anatomy and Human Imaging", "authors": "Haber SN, Knutson B", "year": 2010,
             "journal": "Neuropsychopharmacology", "doi": "10.1038/npp.2009.129", "evidence_type": "Review",
             "finding_en": "Links primate anatomy with human imaging to describe a reward circuit centred on the ventral striatum / nucleus accumbens and its connections with the ventromedial prefrontal cortex and midbrain dopamine neurons.",
             "finding_zh": "结合灵长类解剖与人类影像研究，描述以腹侧纹状体/伏隔核为中心、并与腹内侧前额叶及中脑多巴胺神经元相连的奖赏环路。"},
        ],
    },
    {
        "id": "broca_ifg",
        "name_en": "Broca's Area (Inferior Frontal Gyrus, IFG)",
        "name_zh": "布罗卡区（额下回，IFG）",
        "system_id": "language_perception",
        "hemisphere": "left-dominant",
        "depth": "cortical",
        "parcellations": {"destrieux": ["G_front_inf-Opercular", "G_front_inf-Triangul"],
                          "hcp_mmp": ["44", "45", "IFSp"],
                          "subcortical": []},
        "mni_approx": [-50, 20, 12],
        "summary_en": "Left-dominant region supporting speech production and syntactic unification, binding words into structured sentences.",
        "summary_zh": "左侧优势脑区，支持言语产生与句法整合，将词语结合为有结构的句子。",
        "koi_concepts": ["Speech Production", "Syntax", "Unification", "Aphasia"],
        "evidence": [
            {"title": "The Brain Basis of Language Processing: From Structure to Function", "authors": "Friederici AD", "year": 2011,
             "journal": "Physiological Reviews", "doi": "10.1152/physrev.00006.2011", "evidence_type": "Review",
             "finding_en": "Reviews the structural and functional language network, describing how Broca's area (BA 44/45) in the left inferior frontal gyrus supports syntactic processing through dorsal and ventral pathways.",
             "finding_zh": "综述语言网络的结构与功能，描述左侧额下回的布罗卡区（BA 44/45）如何通过背侧与腹侧通路支持句法加工。"},
            {"title": "On Broca, brain, and binding: a new framework", "authors": "Hagoort P", "year": 2005,
             "journal": "Trends in Cognitive Sciences", "doi": "10.1016/j.tics.2005.07.004", "evidence_type": "Theoretical Framework",
             "finding_en": "Proposes that Broca's area is not specific to syntax but serves as a unification space where lexical information retrieved from memory is combined into larger structures across phonology, syntax and semantics.",
             "finding_zh": "提出布罗卡区并非句法专属，而是一个“整合空间”，把从记忆中提取的词汇信息在语音、句法与语义层面组合成更大的结构。"},
        ],
    },
    {
        "id": "wernicke_pstg",
        "name_en": "Wernicke's Area (Posterior Superior Temporal Gyrus, pSTG)",
        "name_zh": "韦尼克区（颞上回后部，pSTG）",
        "system_id": "language_perception",
        "hemisphere": "left-dominant",
        "depth": "cortical",
        "parcellations": {"destrieux": ["G_temp_sup-Lateral", "G_temp_sup-Plan_tempo"],
                          "hcp_mmp": ["PBelt", "A5", "A4", "PSL"],
                          "subcortical": []},
        "mni_approx": [-58, -40, 12],
        "summary_en": "Left-dominant posterior temporal region involved in speech comprehension, mapping sounds to meaning within a broader semantic network.",
        "summary_zh": "左侧优势的颞叶后部脑区，参与言语理解，在更广泛的语义网络中将声音映射到意义。",
        "koi_concepts": ["Speech Comprehension", "Semantic Processing", "Phonological Processing", "Aphasia"],
        "evidence": [
            {"title": "The cortical organization of speech processing", "authors": "Hickok G, Poeppel D", "year": 2007,
             "journal": "Nature Reviews Neuroscience", "doi": "10.1038/nrn2113", "evidence_type": "Review / Dual-Stream Model",
             "finding_en": "Proposes a dual-stream model in which a ventral stream involving posterior and middle temporal regions maps speech sounds onto meaning, while a dorsal stream maps sounds onto articulatory representations.",
             "finding_zh": "提出双通路模型：涉及颞叶后部与中部的腹侧通路将言语声音映射到意义，背侧通路则将声音映射到发音表征。"},
            {"title": "Where Is the Semantic System? A Critical Review and Meta-Analysis of 120 Functional Neuroimaging Studies", "authors": "Binder JR, Desai RH, Graves WW, Conant LL", "year": 2009,
             "journal": "Cerebral Cortex", "doi": "10.1093/cercor/bhp055", "evidence_type": "Imaging Meta-Analysis",
             "finding_en": "Meta-analysis of 120 neuroimaging studies identified a distributed, left-lateralised semantic network including posterior temporal cortex, angular gyrus, and lateral and ventral prefrontal regions.",
             "finding_zh": "对 120 项神经影像研究的元分析识别出一个分布式、左侧化的语义网络，包括颞叶后部皮层、角回以及外侧与腹侧前额叶区域。"},
        ],
    },
    {
        "id": "v1",
        "name_en": "Primary Visual Cortex (V1)",
        "name_zh": "初级视觉皮层（V1）",
        "system_id": "language_perception",
        "hemisphere": "bilateral",
        "depth": "cortical",
        "parcellations": {"destrieux": ["S_calcarine", "Pole_occipital"],
                          "hcp_mmp": ["V1"],
                          "subcortical": []},
        "mni_approx": [-8, -88, 4],
        "summary_en": "First cortical stage of visual processing; contains retinotopic maps and neurons selective for orientation and other basic visual features.",
        "summary_zh": "视觉加工的第一个皮层阶段；包含视网膜拓扑图，以及对方位等基本视觉特征具有选择性的神经元。",
        "koi_concepts": ["Visual Perception", "Retinotopic Mapping", "Feature Detection", "Bottom-Up Processing"],
        "evidence": [
            {"title": "Receptive fields, binocular interaction and functional architecture in the cat's visual cortex", "authors": "Hubel DH, Wiesel TN", "year": 1962,
             "journal": "The Journal of Physiology", "doi": "10.1113/jphysiol.1962.sp006837", "evidence_type": "Electrophysiology Landmark",
             "finding_en": "Showed that neurons in primary visual cortex respond selectively to edges of particular orientations and are organised into orientation columns, laying the foundation for understanding cortical visual processing.",
             "finding_zh": "发现初级视觉皮层神经元对特定方位的边缘具有选择性反应，并组织成方位柱，为理解皮层视觉加工奠定了基础。"},
            {"title": "Visual Field Maps in Human Cortex", "authors": "Wandell BA, Dumoulin SO, Brewer AA", "year": 2007,
             "journal": "Neuron", "doi": "10.1016/j.neuron.2007.10.012", "evidence_type": "Review",
             "finding_en": "Reviews fMRI methods for mapping retinotopic visual field maps in human cortex, beginning with V1 in the calcarine sulcus, and how these maps organise visual processing.",
             "finding_zh": "综述利用 fMRI 绘制人类皮层视网膜拓扑视野图的方法，从距状沟内的 V1 开始，并讨论这些图谱如何组织视觉加工。"},
        ],
    },
    {
        "id": "cerebellum",
        "name_en": "Cerebellum",
        "name_zh": "小脑",
        "system_id": "executive_control",
        "hemisphere": "bilateral",
        "depth": "subcortical",
        "parcellations": {"destrieux": [], "hcp_mmp": [],
                          "subcortical": ["Left-Cerebellum-Cortex", "Right-Cerebellum-Cortex"],
                          "note": "Not part of the cortical Destrieux or HCP-MMP parcellations; FreeSurfer aseg labels given. Grouped with executive control here because of its cognitive and affective contributions."},
        "mni_approx": [-26, -66, -34],
        "summary_en": "Beyond motor coordination, the cerebellum contributes to executive function, language, spatial processing and emotion regulation.",
        "summary_zh": "除运动协调外，小脑还参与执行功能、语言、空间加工与情绪调节。",
        "koi_concepts": ["Cerebellar Cognitive Affective Syndrome", "Executive Function", "Cognitive Timing", "Emotion Regulation"],
        "evidence": [
            {"title": "The cerebellar cognitive affective syndrome", "authors": "Schmahmann JD, Sherman JC", "year": 1998,
             "journal": "Brain", "doi": "10.1093/brain/121.4.561", "evidence_type": "Lesion Study",
             "finding_en": "Described a cerebellar cognitive affective syndrome in patients with cerebellar lesions, including executive, visuospatial and language difficulties and personality or emotional changes.",
             "finding_zh": "描述了小脑损伤患者出现的小脑认知情感综合征，包括执行、视觉空间与语言方面的困难，以及人格或情绪改变。"},
            {"title": "Functional topography in the human cerebellum: A meta-analysis of neuroimaging studies", "authors": "Stoodley CJ, Schmahmann JD", "year": 2009,
             "journal": "NeuroImage", "doi": "10.1016/j.neuroimage.2008.08.039", "evidence_type": "Imaging Meta-Analysis",
             "finding_en": "Meta-analysis of neuroimaging studies found a functional topography in the cerebellum: sensorimotor tasks engaged anterior lobules, while language, spatial and executive tasks engaged posterior lobules.",
             "finding_zh": "对神经影像研究的元分析发现小脑存在功能拓扑：感觉运动任务激活前叶，而语言、空间与执行任务激活后叶。"},
        ],
    },
]

# ---------------------------------------------------------------------------
# White-matter tracts (control points in normalised pos_3d viewer space)
# ---------------------------------------------------------------------------
TRACTS = [
    {"id": "uncinate_fasciculus", "name_en": "Uncinate Fasciculus", "name_zh": "钩束",
     "from_region": "vmpfc", "to_region": "amygdala",
     "control_points": [[-0.06, -0.22, 0.40], [-0.20, -0.36, 0.30], [-0.34, -0.34, 0.06], [-0.31, -0.25, -0.04]],
     "role_en": "Hooks around the Sylvian fissure to connect orbitofrontal / ventromedial prefrontal cortex with the anterior temporal lobe and amygdala, carrying fronto-limbic communication involved in emotion regulation and memory–emotion associations.",
     "role_zh": "绕过外侧裂，连接眶额/腹内侧前额叶与前颞叶及杏仁核，传递参与情绪调节和记忆–情绪联结的额–边缘系统信息。"},
    {"id": "cingulum_bundle", "name_en": "Cingulum Bundle", "name_zh": "扣带束",
     "from_region": "acc", "to_region": "hippocampus",
     "control_points": [[-0.06, 0.38, 0.22], [-0.07, 0.46, -0.05], [-0.07, 0.40, -0.40], [-0.14, 0.05, -0.52], [-0.30, -0.15, -0.30]],
     "role_en": "Arches within the cingulate gyrus from frontal regions back toward the medial temporal lobe, linking anterior cingulate and default-mode regions with the hippocampus to support memory and self-referential processing.",
     "role_zh": "在扣带回内从前部脑区向后弓形延伸至内侧颞叶，将前扣带回与默认模式脑区同海马体相连，支持记忆与自我参照加工。"},
    {"id": "arcuate_fasciculus", "name_en": "Arcuate Fasciculus", "name_zh": "弓状束",
     "from_region": "wernicke_pstg", "to_region": "broca_ifg",
     "control_points": [[-0.74, 0.17, -0.36], [-0.78, 0.30, -0.18], [-0.76, 0.34, 0.02], [-0.70, 0.24, 0.12]],
     "role_en": "Dorsal language pathway arching around the Sylvian fissure between posterior temporal language regions and inferior frontal (Broca's) regions, supporting phonological processing and speech repetition.",
     "role_zh": "背侧语言通路，绕外侧裂连接颞叶后部语言区与额下回（布罗卡）区域，支持语音加工与言语复述。"},
    {"id": "corpus_callosum", "name_en": "Corpus Callosum", "name_zh": "胼胝体",
     "from_region": "acc", "to_region": "pcc_precuneus",
     "control_points": [[-0.30, 0.10, 0.30], [-0.15, 0.20, 0.34], [0.0, 0.22, 0.30], [0.15, 0.20, 0.30], [0.30, 0.12, 0.26],
                        [0.30, 0.10, -0.10], [0.15, 0.24, -0.28], [0.0, 0.26, -0.34], [-0.15, 0.22, -0.34], [-0.28, 0.12, -0.30]],
     "role_en": "The brain's largest commissure, transferring information between the left and right hemispheres. Shown here as a midline interhemispheric bridge whose fibres radiate toward anterior (ACC) and posterior (PCC) medial regions.",
     "role_zh": "大脑最大的连合纤维，在左右半球之间传递信息。此处以中线半球间桥梁呈现，其纤维向前（ACC）与向后（PCC）内侧脑区放射。"},
]

# ---------------------------------------------------------------------------
# Guided tours
# ---------------------------------------------------------------------------
TOURS = [
    {"id": "emotion_regulation", "name_en": "Emotion & Regulation Circuit", "name_zh": "情绪与调节环路",
     "description_en": "From detecting emotional salience to top-down regulation and value-based meaning.",
     "description_zh": "从检测情绪显著性，到自上而下的调节与基于价值的意义生成。",
     "steps": [
        {"region_id": "amygdala", "caption_en": "The amygdala flags emotionally salient or threatening cues.", "caption_zh": "杏仁核标记具有情绪显著性或威胁性的线索。"},
        {"region_id": "anterior_insula", "caption_en": "The anterior insula reads the body's response and shapes subjective feeling.", "caption_zh": "前脑岛读取身体反应，塑造主观感受。"},
        {"region_id": "acc", "caption_en": "The anterior cingulate integrates emotion with cognitive demand and signals conflict.", "caption_zh": "前扣带回整合情绪与认知需求，并提示冲突。"},
        {"region_id": "dlpfc", "caption_en": "The dlPFC maintains goals and supports reappraisal and top-down control.", "caption_zh": "背外侧前额叶维持目标，支持认知重评与自上而下的控制。"},
        {"region_id": "vmpfc", "caption_en": "The vmPFC assigns affective meaning and value, helping calm amygdala responses.", "caption_zh": "腹内侧前额叶赋予情绪意义与价值，帮助平复杏仁核反应。"},
     ]},
    {"id": "memory_self_reflection", "name_en": "Memory & Self-Reflection (DMN)", "name_zh": "记忆与自我反思（默认模式网络）",
     "description_en": "How memories of the past feed self-reflection, meaning and imagination of the future.",
     "description_zh": "关于过去的记忆如何滋养自我反思、意义建构与对未来的想象。",
     "steps": [
        {"region_id": "hippocampus", "caption_en": "The hippocampus binds events with their context into episodic memories.", "caption_zh": "海马体将事件与其情境绑定为情景记忆。"},
        {"region_id": "pcc_precuneus", "caption_en": "The PCC / precuneus, a default-mode hub, supports autobiographical recall and self-reflection.", "caption_zh": "作为默认模式枢纽的后扣带回/楔前叶，支持自传体回忆与自我反思。"},
        {"region_id": "vmpfc", "caption_en": "The vmPFC links remembered experiences with personal value and affective meaning.", "caption_zh": "腹内侧前额叶将回忆的经历与个人价值及情绪意义联系起来。"},
        {"region_id": "dlpfc", "caption_en": "The dlPFC organises and monitors retrieval in service of current goals.", "caption_zh": "背外侧前额叶围绕当前目标组织并监控记忆提取。"},
     ]},
    {"id": "language_meaning", "name_en": "Language & Meaning Pathway", "name_zh": "语言与意义通路",
     "description_en": "From seeing written words to understanding meaning and producing speech.",
     "description_zh": "从看到文字，到理解意义，再到产生言语。",
     "steps": [
        {"region_id": "v1", "caption_en": "Primary visual cortex performs early analysis of written or signed visual input.", "caption_zh": "初级视觉皮层对书写或手语等视觉输入进行早期分析。"},
        {"region_id": "wernicke_pstg", "caption_en": "Posterior temporal regions map sounds and word forms onto meaning.", "caption_zh": "颞叶后部区域将声音与词形映射到意义。"},
        {"region_id": "broca_ifg", "via_tract": "arcuate_fasciculus", "caption_en": "Via the arcuate fasciculus, Broca's area unifies words into sentences and supports speech production.", "caption_zh": "经由弓状束，布罗卡区将词语整合为句子并支持言语产生。"},
        {"region_id": "cerebellum", "caption_en": "The cerebellum helps coordinate the timing of speech and contributes to language processing.", "caption_zh": "小脑帮助协调言语的时间节奏，并参与语言加工。"},
     ]},
]


def build():
    regions = []
    for r in REGIONS:
        r = dict(r)
        r["pos_3d"] = mni_to_pos3d(r["mni_approx"])
        for e in r["evidence"]:
            e["url"] = doi(e["doi"])
        # order keys
        keys = ["id", "name_en", "name_zh", "system_id", "hemisphere", "depth", "parcellations",
                "mni_approx", "pos_3d", "summary_en", "summary_zh", "koi_concepts", "evidence"]
        regions.append({k: r[k] for k in keys})
    tracts = []
    for t in TRACTS:
        t = dict(t)
        t["color"] = TRACT_COLORS[t["id"]]
        keys = ["id", "name_en", "name_zh", "from_region", "to_region", "control_points", "color", "role_en", "role_zh"]
        tracts.append({k: t[k] for k in keys})
    data = {"metadata": METADATA, "systems": SYSTEMS, "regions": regions, "tracts": tracts, "guided_tours": TOURS}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"wrote {os.path.normpath(OUT)}: {len(regions)} regions, {len(tracts)} tracts, {len(TOURS)} tours")
    for r in regions:
        print(f"  {r['id']:18s} mni={r['mni_approx']} pos={r['pos_3d']} shell_r={shell_radius(r['pos_3d']):.3f}")


if __name__ == "__main__":
    build()
