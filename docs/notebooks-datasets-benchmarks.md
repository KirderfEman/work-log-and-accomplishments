# Notebooks, Datasets, Models & Benchmarks — kirderf

Beyond competitions: public code, data artifacts, published models and authored
LLM benchmarks on [Kaggle](https://www.kaggle.com/kirderf).

---

## Notebooks — Expert tier (rank #531, peak #338 of ~57k)

78 public notebooks · **3 gold, 2 silver, 12 bronze medals**

### Gold-medal notebooks

| Votes | Notebook | Context |
|---|---|---|
| 303 🥇 | [Fast ensemble of multi solutions + scores analysis](https://www.kaggle.com/code/kirderf/fast-ensemble-of-multi-solutions-scores-analysis) | Santa 2024 — perplexity-permutation solver; fast GPU ensemble merging of many candidate solutions with score analysis |
| 148 🥇 | [Mayo inference, memory and GPU quota efficient](https://www.kaggle.com/code/kirderf/mayo-inference-memory-and-gpu-quota-efficient) | Mayo Clinic STRIP AI — quota/memory-efficient inference engineering |
| 141 🥇 | [Basic PostP. with different submissions](https://www.kaggle.com/code/kirderf/basic-postp-with-different-submissions) | BMS Molecular Translation — post-processing toolkit across submissions |

### Other notable notebooks

| Votes | Notebook | Notes |
|---|---|---|
| 83 | [NeurIPS 2025 Community Baselines Improvements](https://www.kaggle.com/code/kirderf/neurips-2025-community-baselines-improvements) | Improved open baselines for the NeurIPS 2025 comp |
| 31 | [Hull Market Prediction — NN sharpe edition](https://www.kaggle.com/code/kirderf/hull-market-prediction-nn-sharpe-edition) | NN approach optimizing Sharpe-style objective |
| 30 | [Kore2022 winrate evaluation multiprocessing](https://www.kaggle.com/code/kirderf/kore2022-winrate-evaluation-multiprocessing) | Parallel win-rate eval harness for agent comps |
| 27 | [Road Accident Risk — Hill Climbing Ensemble](https://www.kaggle.com/code/kirderf/road-accident-risk-hill-climbing-ensemble) | Greedy hill-climbing ensemble selection |
| 20 | [HandyRL with extra save and load features, amp etc](https://www.kaggle.com/code/kirderf/handyrl-with-extra-save-and-load-features-amp-etc) | Extended HandyRL distributed-RL framework |
| 18 | [52nd place YOLOv5 implementation](https://www.kaggle.com/code/kirderf/52nd-place-yolov5-implementation) | Object detection pipeline |
| 16 | [S3E26 autogluon + pseudolabel-distill-stacking](https://www.kaggle.com/code/kirderf/s3e26-autogluon-pseudolabel-distill-stacking) | The AutoML pipeline behind the 4th-place cirrhosis finish |
| 15 | [Kaggriculture Leaderboard Viewer](https://www.kaggle.com/code/kirderf/kaggriculture-leaderboard-viewer) | Community tooling for the 2026 farming-sim comp |
| 10 | [Multi Agent Project Generator incl MLOps RAG](https://www.kaggle.com/code/kirderf/multi-agent-project-generator-incl-mlops-rag) | Agentic project scaffolding with MLOps + RAG |
| 8 | [Locating Bacterial Flagellar Motors — 61/1175 rank](https://www.kaggle.com/code/kirderf/locating-bacterial-flagellar-motors-61-1175-rank) | 3D cryo-ET particle picking |
| 7 | [CMI-submit 9 models 1h inference](https://www.kaggle.com/code/kirderf/cmi-submit-9-models-1h-inference) | 9-model ensemble inside a 1-hour inference budget |
| 6 | [Swedish Language Adaptation of Gemma-2-2B v2](https://www.kaggle.com/code/kirderf/swedish-language-adaptation-of-gemma-2-2bv2) | Full fine-tune recipe behind the published model |
| — | *name-that-llm v12a…v22a* (8+ versions, Nov 2026) | LLM fingerprinting/identification research series |
| — | [PhysioNet 98th place solution — Training+Inference](https://www.kaggle.com/code/kirderf/physionet-98th-place-solution-training-inference) | Full reproducible pipeline |
| — | [Biohub Cell Lineage Story — bronze medal solution](https://www.kaggle.com/code/kirderf/biohub-cell-lineage-story-bronze-medal-solution) | Analytics-track medal solution |
| — | [S6E9 top-3% writeup — OOF/Pu/Pr 0.9467/0.9456](https://www.kaggle.com/code/kirderf/s6e9-top-3-writeup-oof-pu-pr-0-9467-9467-0-9456) | OOF-aligned public/private score methodology |

---

## Datasets — Contributor tier

128 datasets — mostly reusable pipeline artifacts published for the community:
competition-derived TFRecord packs (e.g. six ~100 GB `tfrecords1024landmark`
shards for Landmark 2021 training), offline package bundles
(`stablebaselineoffline`, `Gast-0.2.2`, VSAC/MAGSAC++ installers), pre-trained
model weights (`bv-comp-public-models`, `2ndplacedsorginal`), and utility data
(`bengali dataset for TPU kernels`, 2.3 GB, most-downloaded).

---

## Models — Kaggle Model Hub

- **[Swedish Language Adaptation of Gemma-2-2B](https://www.kaggle.com/models/kirderf/swedish-language-adaptation-of-gemma-2-2b)** (public, Apache 2.0, fine-tunable, ~4.7 GB) — published with full train/inference notebook
- Private/competition models: **SpatialGroundingVQA Qwen3-VL-8B** (17.5 GB, spatial-grounding VQA), **Qwen3.8-27B Swift-1.5 W4A16-post** and **ukisai-Swift-1.5-Qwen3.8-27b W4A16-AWQ** (~19.7 GB quantized LLMs)

---

## Kaggle Benchmarks (authored)

3 public benchmarks · 19 benchmark tasks — early adopter of the `kaggle-benchmarks`
SDK ("Benchmark Task local builder" badge, ~3.5k issued).

| Benchmark | Tasks | Models evaluated | Description |
|---|---|---|---|
| [CogFlex — Measuring Progress Toward AGI](https://www.kaggle.com/benchmarks/kirderf/cogflex) | 11 | 28 | Neuropsychological executive-function battery for frontier LLMs (WCST, Stroop, Tower of London, TMT-B, N-back, error monitoring, dual-task interference, recursive rules, NP-hard scheduling, proactive interference, Precedence Labyrinth) — 530 procedurally generated contamination-resistant instances, deterministic scoring, no LLM-as-judge. [Hackathon writeup](https://www.kaggle.com/competitions/kaggle-measuring-agi/writeups/new-writeup-1775849057632) |
| [RSNA Knee — LLM label-extraction benchmark](https://www.kaggle.com/benchmarks/kirderf/rsna-knee-llm-label-extraction-benchmark) | 1 | 21 | Extract 12 labels from knee MRI reports in one call; macro ROC-AUC vs radiologist gold labels |
| [RSNA Knee — LLM label-extraction benchmark AUC10](https://www.kaggle.com/benchmarks/kirderf/rsna-knee-llm-label-extraction-benchmark-auc10) | 7 | 32 | Expanded variant incl. vision tasks (mosaic-per-study AUC metric) |

---

## Discussions — Grandmaster tier (legacy track)

- **1,385 discussion posts**; achieved **Discussion Grandmaster** in Sept 2022 —
  peak rank **#30**, the **first Swedish Kaggle Grandmaster** (verified via
  community EDA). The track was retired in 2025; the *Discussions Legacy
  Grandmaster* award was issued to only **115** users ever.
- Most-upvoted community topic: *"I'm now Kaggle Grandmaster"* — 154 votes, 317 comments.
- Long-running habit of publishing solution writeups (32 total) — the mechanism
  by which most competition silver medals were converted into community knowledge.
