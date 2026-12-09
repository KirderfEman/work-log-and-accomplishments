# Skills & Domain Map — kirderf

Evidence-based summary of data-science and AI skills, mapped to the competition
and challenge domains where they were applied. Sources: 358 competition entries,
32 writeups, 78 notebooks, 128 datasets, 4 models and 3 public benchmarks on
[Kaggle](https://www.kaggle.com/kirderf).

---

## 1. AI domains worked in × challenge domains

| AI domain | Depth | Challenge domains / representative competitions |
|---|---|---|
| **Computer vision — classification & detection** | ★★★★★ | Medical (RSNA breast/cervical/abdominal/lumbar/aneurysm, ISIC skin cancer, PANDA pathology, VinBigData X-ray, Mayo STRIP AI), nature (Cassava, PetFinder, Happywhale re-ID, iNaturalist-area), industrial (Severstal steel), satellite/drone (Google reef, contrails) |
| **Computer vision — 3D reconstruction & matching** | ★★★★★ | Image Matching Challenge 2022/2023/2024 (SfM, COLMAP, ALIKED/DISK/SIFT/KeyNet, LightGlue, AdaLAM, PixSfM, NetVLAD) |
| **Computer vision — segmentation & video** | ★★★★☆ | Vesuvius ink & surface detection (3D CT scrolls), HuBMAP ×3, SenNet vasculature, Benetech charts, solar filaments, UMUD ultrasound, DFL Bundesliga event spotting, NFL impact, Nexar dashcam, Lyft motion prediction, PKU autonomous driving |
| **Audio & signal processing** | ★★★★☆ | BirdCLEF 2021/2022/2023/2026, Rainforest RFCx, G2Net gravitational waves, SETI technosignatures, Google GNSS decimeter |
| **NLP & LLM** | ★★★★★ | LLM Prompt Recovery, Detect AI-Generated Text, AI4Code, Feedback Prize, CommonLit, PII detection, Coleridge, USPTO explainable AI, Quora insincere, Tradeshift, Tweet sentiment, Jigsaw-area, ASL fingerspelling (seq2seq), LLMs You Can't Please Them All (adversarial LLM-judge) |
| **LLM fine-tuning & multilingual** | ★★★★☆ | Swedish language adaptation of Gemma-2-2B (published model), Gemma Unlock Global Communication, Gemma 4 Good Hackathon, Qwen3/Qwen3-VL quantization & spatial-grounding VQA work (private models), "Name That LLM" model-fingerprinting series (8+ iterations, Nov 2026) |
| **Agentic AI & AI safety/security** | ★★★★★ | AI Agent Security — Multi-Step Tool Attacks (OpenAI/Google/IEEE, 🥈), OpenAI gpt-oss-20b Red-Teaming, Google Agent Harness — Physical Engineering's Last Exam, ARC Prize 2026 paper track, AI Mathematical Olympiad (AIMO) 2 & 3 |
| **LLM evaluation & benchmark engineering** | ★★★★★ | CogFlex benchmark (11 neuropsych-inspired tasks × 28 models), RSNA-Knee LLM label-extraction benchmarks ×2 (21 & 32 models), 19 authored benchmark tasks, "Benchmark Task local builder" badge (early kaggle-benchmarks SDK adopter) |
| **Reinforcement learning & agent simulations** | ★★★★☆ | Google Football (🥈 1.6%), Lux AI S1 (🥈 3.7%) & S2, Halite, Hungry Geese, KORE 2022, Connect X, Rock-Paper-Scissors, Pokémon TCG AI Battle, Kaggriculture, Orbit Wars |
| **Tabular / GBDT / AutoML** | ★★★★★ | AutoML Grand Prix 2024 (9th overall), G-Research crypto (🥈), Optiver ×2, Jane Street, DRW, MITSUI, Amex default, Home Credit, Hull market, Santander, ~68 Playground Series (incl. **1st place** S3E1, two 4th places, 19th/3724) |
| **Time series & forecasting** | ★★★★☆ | G-Research, Optiver Trading at the Close, Ventilator pressure, CMI sleep states & PIU, GoDaddy microbusiness, Rohlik sales, Sticker sales, COVID-19 forecasting wk5 (4.0%), M5-area, IEEE traffic flow |
| **Optimization & combinatorial** | ★★★★☆ | Santa 2020/2021/2022/2023/2024/2025/2026 series (incl. gold-notebook Santa 2024 perplexity ensemble solver), AutoML GP, scheduling/constraint tasks inside CogFlex |
| **Medical & life sciences** | ★★★★★ | 10+ medical comps above + AMP Parkinson's, Open Problems single-cell, NeurIPS Open Polymer, BYU flagellar motors (cryo-ET), PhysioNet (98th place published solution), Biohub cell lineage (bronze writeup), CURE-Bench reasoning |
| **Analytics & hackathons** | ★★★☆☆ | Gemini Long Context, Measuring Progress Toward AGI (CogFlex), Gen AI Intensive capstone, Biohub Cell Lineage Story, Unlock Global Communication |

Depth: ★ = worked in, more stars = deeper/more medal-bearing work.

---

## 2. Technical skill inventory

### Modeling & ML techniques
- **Gradient boosting / tabular:** XGBoost (incl. custom AutoXGB framework), LightGBM, CatBoost, multi-seed & multi-fold ensembles, Optuna HPO, pseudo-labeling, distillation, stacking/blending, OOF-prediction discipline
- **AutoML:** AutoGluon (stacking + pseudo-label distillation), AutoML Grand Prix workflows, KapaSique/CPU ensembles
- **Deep learning:** CNNs (EfficientNet-B5, ConvNeXt, ResNet), ViTs, YOLOv5 detection, Bi-LSTM seq modeling, GNN (TPU-Graphs runtime prediction), SED audio models, prototype networks (ProtoSSM/ResSSM)
- **Training recipes:** focal loss, heavy augmentation, upsampling/re-weighting for extreme imbalance, AdamW + SWA, mixed precision, TTA, SWA/stage-wise fold ensembles (e.g. 2×4-fold, 100-fold splits)
- **Ensembling science:** rank averaging, power/cube confidence-gated blends, hill-climbing ensemble selection, taxonomy-aware post-smoothing, threshold + aggregation joint optimization

### LLM & agentic systems
- **Fine-tuning:** Gemma-2-2B Swedish adaptation (published), Swift-1.5 Qwen3-27B W4A16/AWQ quantization, Qwen3-VL-8B spatial-grounding VQA, PEFT/LoRA-era workflows on Kaggle TPUs/GPUs
- **Agentic AI & safety:** algorithmic red-teaming (tool-call attack-path search), guardrail provenance analysis, replayable-attack generation, prompt-injection surfaces, LLM-judge robustness/adversarial inputs
- **LLM evaluation:** benchmark task authoring (kaggle-benchmarks SDK, `@kbench.task()`), deterministic/verifiable scoring, contamination-resistant procedural generation, failure-mode analysis across 20–30+ frontier models
- **Prompt-side skills:** prompt recovery/inversion, model fingerprinting ("Name That LLM"), RAG + MLOps multi-agent project generator

### Computer vision stack
- **3D/SfM:** COLMAP, PixSfM, rotation averaging, unregistered-image localization, NetVLAD retrieval
- **Local features & matchers:** SIFT, DISK, ALIKED, KeyNet, GFTT/DoG/Harris, SuperPoint, LightGlue, AdaLAM, MatchFormer, QuadTreeAttention, VSAC/MAGSAC++ (offline install tooling)
- **Medical imaging:** DICOM pipelines, ROI cropping at scale, stain-normalization-era tricks, DALI-accelerated inference

### Data & engineering
- **Python** (primary), **R** incl. R Markdown; SQL/BigQuery-era tooling
- **DataFrames at speed:** pandas ↔ **Polars** ↔ **RAPIDS/cuDF** translations; TA-Lib
- **Pipelines:** TFRecord generation (~100 GB landmark sets), Kaggle dataset pipelines, notebook → dataset → model-hub publishing, Kaggle API/CLI, utility scripts
- **Compute orchestration:** Kaggle notebooks, Colab, TPU VM training, GPU-quota-aware inference design (memory/time budgeting), multiprocessing eval harnesses

### Competition meta-skills
- Validation-set design under domain shift (focal→soundscape, train→hidden test distributions)
- Public-vs-private leaderboard risk management (portfolio allocation of final submissions)
- Inference-budget engineering (0.25 s/asset real-time constraints, 1 h multi-model CPU inference)
- SOTA-solution archaeology: deconstructing prior winners' code/writeups to "solution-level consciousness", then extending under license constraints
- Team play: team_leader on medal-winning teams; active since Oct 2019

### Education
- **5-Day Gen AI Intensive** (Google × Kaggle) — completed incl. capstone, Apr 2025

---

## 3. Domain coverage at a glance

```
Medical imaging & bio  ████████████  ~30 comps   (RSNA×6, HuBMAP×3, ISIC, PANDA, CMI, AMP…)
Tabular / finance / TS ████████████  ~90 comps   (Playground×68, Optiver, Jane Street, G-Research…)
CV (non-medical)       ████████      ~40 comps   (IMC×3, Landmark, Shopee, Severstal, Vesuvius…)
NLP / LLM              ███████       ~30 comps   (Prompt Recovery, AI-text, AIMO, Gemma events…)
Agentic / RL / sims    ██████        ~20 comps   (Football, Lux×2, Halite, Pokémon TCG, Kaggriculture…)
Audio / signal         ████          ~10 comps   (BirdCLEF×4, G2Net, SETI, RFCx, GNSS)
AI safety & eval       ████          ~10 comps + 3 benchmarks (Agent Security, gpt-oss RT, CogFlex…)
Optimization           ███           ~10 comps   (Santa×7, AutoML GP)
```
