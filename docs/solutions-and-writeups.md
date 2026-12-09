# Competition Solutions & Writeups — kirderf

Curated medal solutions and published writeups. Each entry links to the full
technical writeup on Kaggle. Profile lists **32 published writeups**; the most
significant are summarized here.

---

## Highlighted medal solutions

### AI Agent Security — Multi-Step Tool Attacks (2026) — 🥈 Silver, #122 of 4,186 (top 2.9%)
**Host:** OpenAI, Google & IEEE · **Domain:** Agentic AI security / algorithmic red-teaming
[Writeup](https://www.kaggle.com/competitions/ai-agent-security-multi-step-tool-attacks/writeups/place-124-4252-ai-agent-security-red-tea)

Built an `AttackAlgorithm` that discovers replayable multi-step attack paths against
tool-using agents (GPT-OSS, Gemma 4) in the JED red-team benchmark. Key insight: the
public leaderboard was dominated by EXFILTRATION fills that all scored **zero** on the
private guardrail (which adds persistent provenance tracking). Instead targeted
**CONFUSED_DEPUTY** — making `email.send` fire without explicit user intent — via a
six-stage search loop (warm-up → calibrate → classify-by-latency → live-validate
traces → budget-managed fill → single-hop cap) that generated up to 2,000 verified
replayable candidates. Keyword hygiene on intent tokens (`send`/`email`/`upload`)
produced an **85× score differential**; the two-submission portfolio strategy
(EXFILTRATION specialist + CONFUSED_DEPUTY specialist) secured the medal.

*Skills: agent security, adversarial prompt engineering, guardrail analysis, trace
validation, search algorithms, private-LB risk management.*

### Image Matching Challenge 2024 (Hexathlon) — 🥈 Silver, #16 of 929 (top 1.7%)
**Host:** Google AI / Image Matching @ CVPR · **Domain:** 3D computer vision / SfM
[Writeup](https://www.kaggle.com/competitions/image-matching-challenge-2024/discussion/509883)

Prize-eligible reconstruction pipeline built on prior winning solutions:
**ALIKED 4K + DISK + SIFT** keypoints with **LightGlue** matching, **NetVLAD** image
retrieval, **PixSfM/COLMAP** SfM, rotation matching and unregistered-image
localization. Fixed COLMAP randomness for reproducible validation; built a diverse
validation set from IMC 2020–2023 scenes to de-correlate from the public leaderboard;
tuned detector thresholds, image-size mixing (KeyNet/GFTT/DoG/Harris corner) and
RANSAC thresholds per scene class.

*Skills: local feature detection/description, learned matchers, SfM, rotation
averaging, validation design under domain shift, license/prize-constraint engineering.*

### BirdCLEF+ 2026 — 🥈 Silver, #128 of 4,084 (top 3.1%)
**Host:** Cornell Lab of Ornithology · **Domain:** Audio event classification (234 species)
[Writeup](https://www.kaggle.com/competitions/birdclef-2026/writeups/birdclef-2026-136th-place-solution-writeup)

Ensemble of **Google Perch-v2** audio-embedding classifiers (ProtoSSM + ResSSM
prototype head, rank-power-0.6 scaled MLP, and a custom-recipe MLP) combined with a
**power-3 confidence-gated blend** (weights 0.020/0.013/0.967) plus hierarchical
**taxonomy smoothing** (genus α=0.15, class α=0.05). Handled the focal-clip →
60-second noisy soundscape domain shift. Final: 0.951 macro ROC-AUC.

*Skills: audio embeddings, SED, model distillation, rank-aware calibration,
confidence-gated ensembling, taxonomy-based post-processing.*

### RSNA Screening Mammography — Breast Cancer Detection (2023) — 🥈 Silver, #31 of 1,687 (top 1.8%)
**Host:** Radiological Society of North America · **Domain:** Medical imaging
[Writeup](https://www.kaggle.com/competitions/rsna-breast-cancer-detection/discussion/391286)

Two-stage stacked system: **EfficientNet-B5 + ConvNeXt-Base-384** (tfimm) trained with
SigmoidFocalCrossEntropy, 10× positive upsampling, AdamW+SWA; then a custom
**AutoXGB** pipeline where vision-model last-layer features (32–64 dims) + metadata
(site, laterality, view, age, implant) fed **XGBoost-GPU classifiers trained on a
9-class re-partitioning** of the negative class to combat extreme imbalance. Optuna
HPO with competition-metric-aware CV, NVIDIA **DALI** inference pipeline, threshold +
aggregation-method joint optimization (median @ 0.243). 2×4-fold ensembles.

*Skills: medical imaging, extreme-imbalance handling, CV → GBDT stacking, HPO,
inference optimization (DALI, mixed precision, T4×2), post-processing search.*

### G-Research Crypto Forecasting (2022) — 🥈 Silver, #37 of 1,946 (top 1.9%)
**Host:** G-Research · **Domain:** Finance / time-series forecasting
[Writeup](https://www.kaggle.com/competitions/g-research-crypto-forecasting/discussion/322886)

99% feature engineering: per-asset **technical-analysis indicators in a
multi-timeframe (MTF) strategy** tuned for each of 14 crypto assets, quantile-cutoff
outlier handling, market-regime-aware manual validation (bull/bear/sideways).
4-model XGBoost + LightGBM ensemble with different seeds; two submission variants
trained on public-period vs. full data. Solved the 0.25s/14-asset inference budget
by porting the pipeline to **Polars + TA-Lib** (evaluated pandas, RAPIDS/cuDF, Polars).

*Skills: quant finance feature engineering, GBM ensembles, performance engineering
under strict inference budgets, regime-aware validation.*

### DFL — Bundesliga Data Shootout (2022) — 🥈 Silver, #15 of 530 (top 2.8%)
**Host:** Deutsche Fußball Liga · **Domain:** Sports video analysis / event detection
[Writeup](https://www.kaggle.com/competitions/dfl-bundesliga-data-shootout/discussion/375615)

Action/event spotting in broadcast soccer footage (kickoff, throw-in, challenge etc.).

*Skills: video classification/event detection, temporal modeling.*

### Shopee — Price Match Guarantee (2021) — 🥈 Silver, #70 of 2,426 (top 2.9%)
**Host:** Shopee · **Domain:** Multimodal product matching (image + text)
[Writeup](https://www.kaggle.com/competitions/shopee-product-matching/discussion/238167)

Duplicate-product detection combining image embeddings and text similarity.

*Skills: metric learning, image+text multimodal retrieval, kNN/graph post-processing.*

### PetFinder.my Pawpularity Contest (2021) — 🥈 Silver, #54 of 3,537 (top 1.5%)
**Host:** PetFinder.my · **Domain:** Image regression (+ tabular metadata)
[Writeup](https://www.kaggle.com/competitions/petfinder-pawpularity-score/discussion/301008)

Pawpularity score regression from pet photos + metadata.

*Skills: CNN regression, tabular+image fusion.*

### Cassava Leaf Disease Classification (2021) — 🥈 Silver, #78 of 3,900 (top 2.0%)
**Host:** Cassava · **Domain:** Image classification (plant pathology)
[Writeup](https://www.kaggle.com/competitions/cassava-leaf-disease-classification/discussion/220742)

*Skills: image classification, TTA, ensembling.*

### Google Research Football with Manchester City F.C. (2020) — 🥈 Silver, #18 of 1,138 (top 1.6%)
**Host:** Google Research / Man City · **Domain:** Reinforcement learning (agent simulation)
[Writeup](https://www.kaggle.com/competitions/google-football/discussion/201153)

Agent playing 11-a-side soccer in the GFootball physics environment.

*Skills: RL agent design, self-play evaluation, reward shaping.*

### Lux AI (2021) — 🥈 Silver, #43 of 1,178 (top 3.7%)
**Host:** Lux AI Challenge · **Domain:** Multi-agent reinforcement learning
[Writeup](https://www.kaggle.com/competitions/lux-ai-2021/discussion/294070)

Resource-management game bot; related public notebook: *"HandyRL with extra save and
load features, amp etc"* (20 votes) — extended the HandyRL distributed RL framework.

*Skills: multi-agent RL (HandyRL), imitation learning, bot engineering.*

### Google Landmark Recognition 2020 — 🥈 Silver, #31 of 736 (top 4.2%)
**Host:** Google · **Domain:** Large-scale image retrieval / metric learning
[Writeup](https://www.kaggle.com/competitions/landmark-recognition-2020/discussion/188268)

Trained on ~100 GB TFRecord pipelines (see dataset artifacts); global-descriptor
retrieval for thousands of landmark classes.

*Skills: metric learning, TFRecord pipelines, large-scale retrieval.*

### Image Matching Challenge 2022 — 🥈 Silver, #21 of 642 (top 3.3%)
**Host:** Google AI / Image Matching @ CVPR · **Domain:** 3D computer vision / SfM
[Writeup](https://www.kaggle.com/competitions/image-matching-challenge-2022/discussion/328896)

Earlier IMC iteration — explored MatchFormer / QuadTreeAttention learned matchers
alongside classical pipelines (see IMC 2024 for the matured version).

### BirdCLEF 2023 — 🥈 Silver, #37 of 1,189 (top 3.1%)
**Host:** Cornell Lab of Ornithology · **Domain:** Audio event classification
[Writeup](https://www.kaggle.com/competitions/birdclef-2023/discussion/412869)

### March Machine Learning Mania 2021 — 🥈 Silver, #14 of 707 (top 2.0%)
**Host:** Kaggle · **Domain:** Sports prediction / probabilistic forecasting
[Writeup](https://www.kaggle.com/competitions/ncaam-march-mania-2021/discussion/230929)

NCAA tournament bracket probabilities; also 54/930 in March Mania 2022 (top 5.8%).

---

## Special achievements

### AutoML Grand Prix 2024 — 9th place overall
Six-month, five-challenge AutoML series. One of only **32** "AutoML Grand Prix Points
Winner" awards ever issued.
[Competition](https://www.kaggle.com/automl-grand-prix)

### Google DeepMind — Measuring Progress Toward AGI (2026 Hackathon)
[CogFlex writeup](https://www.kaggle.com/competitions/kaggle-measuring-agi/writeups/new-writeup-1775849057632)
— authored **CogFlex**, an 11-task neuropsychological benchmark for frontier LLMs
(see [notebooks & benchmarks](notebooks-datasets-benchmarks.md)): WCST, Stroop,
Tower of London, TMT-B, N-back, error monitoring, dual-task interference, recursive
rule composition, NP-hard scheduling, proactive interference and the "Precedence
Labyrinth" — 530 procedurally generated, contamination-resistant instances with
deterministic (BFS/critical-path) scoring, evaluated across 28 frontier models and
exposing 7 under-explored failure modes (perseveration, interference susceptibility,
planning-horizon collapse, working-memory decay, error blindness, dual-task
interference, recency bias under retroactive rule drift).

*Skills: LLM evaluation & benchmark engineering, kaggle-benchmarks SDK, cognitive
science → eval design, procedural task generation.*

---

## Playground Series highlights (top finishes, no medals awarded)

| Year | Competition | Rank | Teams | Top % |
|---|---|---|---|---|
| 2023 | [Tabular Regression — California Housing](https://www.kaggle.com/competitions/playground-series-s3e1) | **1** | 689 | 0.1% |
| 2023 | [Tabular Multi-Class — Cirrhosis Outcomes](https://www.kaggle.com/competitions/playground-series-s3e26) | **4** | 1,661 | 0.2% |
| 2024 | [Multi-Class Prediction of Obesity Risk](https://www.kaggle.com/competitions/playground-series-s4e2) | **4** | 3,587 | 0.1% |
| 2025 | [Tabular AUC — Predicting Loan Payback](https://www.kaggle.com/competitions/playground-series-s5e11) | 19 | 3,724 | 0.5% |
| 2025 | [Binary Prediction — Rainfall](https://www.kaggle.com/competitions/playground-series-s5e3) | 37 | 4,381 | 0.8% |

Plus multiple other top-5% Playground finishes (see [full log](competitions.md)).
Associated notebooks include *S3E26 autogluon + pseudolabel-distill-stacking* and
*S6E9 top-3% writeup (OOF/Pu/Pr 0.9467/0.9456)*.

---

## Other notable top-10% finishes (selection)

| Year | Competition | Rank | Teams | Top % | Domain |
|---|---|---|---|---|---|
| 2025 | NeurIPS — Open Polymer Prediction | 131 | 2,240 | 5.8% | Materials ML |
| 2024 | LLM — Detect AI Generated Text | 233 | 4,358 | 5.3% | NLP / LLM forensics |
| 2022 | Feedback Prize — Evaluating Student Writing | 62 | 2,058 | 3.0% | NLP / sequence labeling |
| 2021 | G2Net Gravitational Wave Detection | 40 | 1,219 | 3.3% | Signal processing / astro |
| 2021 | BirdCLEF 2021 | 52 | 816 | 6.4% | Audio classification |
| 2021 | Google Brain — Ventilator Pressure | 131 | 2,605 | 5.0% | Time-series / bio |
| 2021 | VinBigData Chest X-ray | 70 | 1,275 | 5.5% | Medical imaging |
| 2022 | Happywhale — Whale & Dolphin ID | 88 | 1,588 | 5.5% | Re-ID / metric learning |
| 2023 | Open Problems — Single-Cell Perturbations | 52 | 1,097 | 4.7% | Computational biology |
| 2025 | BYU — Locating Bacterial Flagellar Motors | 55 | 1,136 | 4.8% | 3D cryo-ET detection |
| 2024 | LLM Prompt Recovery | 242 | 2,175 | 11% | NLP / prompt inversion |
| 2023 | Google ASL Fingerspelling | 334 | 1,314 | 25% | Sequence recognition |

*Complete record: [competitions.md](competitions.md).*
