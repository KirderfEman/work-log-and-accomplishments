"""Generate docs/competitions.md from data/kaggle-competitions.json.

Data was collected via the Kaggle MCP `search_competitions` (group=Entered)
and `get_user_profile` tools on 2026-12-09.
"""
import json
from collections import Counter

DOMAIN_TAG_MAP = [
    ("computer vision", "CV"), ("image", "image"), ("video", "video"),
    ("audio", "audio"), ("signal processing", "signal"),
    ("nlp", "NLP"), ("text", "NLP"),
    ("tabular", "tabular"), ("time series analysis", "time-series"),
    ("finance", "finance"), ("investing", "finance"),
    ("optimization", "optimization"),
    ("simulations", "sim-agent"), ("video games", "sim-agent"),
    ("reinforcement learning", "RL"),
    ("agentic", "agentic"), ("artificial intelligence", "AI"),
    ("adversarial learning", "adversarial-AI"), ("cyber security", "security"),
    ("medicine", "medical"), ("health", "medical"), ("biology", "bio"),
    ("astronomy", "astro"), ("geospatial analysis", "geospatial"),
    ("graph", "graph"), ("graph neural network", "GNN"),
    ("sports", "sports"), ("games", "games"),
    ("education", "education"), ("image segmentation", "segmentation"),
    ("image classification", "classification"), ("multilabel classification", "multilabel"),
    ("multiclass classification", "classification"), ("binary classification", "classification"),
    ("regression", "regression"), ("retrieval/ranking", "retrieval"),
    ("mathematics", "math-reasoning"), ("weather and climate", "climate"),
]
METRIC_TAGS = {"custom metric", "competition metric", "auc", "logloss", "rmse", "mse",
               "smape", "accuracy score", "r2 score", "balanced accuracy score",
               "roc auc score", "mean squared log error", "mean squared error",
               "mean absolute percentage error", "cohen kappa score", "quadraticweightedkappa",
               "weightedmeancolumnwiselogloss", "dicefbeta", "buffered_cmAP", "jaccardfbeta",
               "categorizationaccuracy", "weightedlabelrankingaverageprecision",
               "rootmeansquarepercentageerror", "meancolumnwisemae"}


def domain_of(c):
    for t in c["tags"]:
        for k, v in DOMAIN_TAG_MAP:
            if t == k:
                return v
    for t in c["tags"]:
        if t in METRIC_TAGS or t in ("beginner", "intermediate", "pre-trained model"):
            continue
        return t
    return "—"


def pct(c):
    if c["rank"] and c["teams"]:
        return 100 * c["rank"] / c["teams"]
    return None


def main():
    comps = json.load(open("data/kaggle-competitions.json", encoding="utf-8"))
    ranked = [c for c in comps if pct(c) is not None]
    by_pct = sorted(ranked, key=pct)

    cat = Counter(c["category"] for c in comps)
    medals_pts = [c for c in ranked if c["category"] in ("Featured", "Research", "Masters")]
    silver = [c for c in medals_pts if pct(c) <= 5]
    bronze = [c for c in medals_pts if pct(c) <= 10]

    lines = []
    A = lines.append
    A("# Kaggle Competition Log — kirderf")
    A("")
    A("Complete record of competitions entered on Kaggle by "
      "[kirderf](https://www.kaggle.com/kirderf), extracted via the Kaggle API on 2026-12-09.")
    A("")
    A("## Summary")
    A("")
    A(f"- **Entries listed:** {len(comps)} (profile competition count: 271 — the remainder are "
      "community, playground and getting-started entries)")
    A(f"- **By category:** " + ", ".join(f"{k} {v}" for k, v in cat.most_common()))
    all5 = [c for c in ranked if pct(c) <= 5]
    all10 = [c for c in ranked if pct(c) <= 10]
    A(f"- **Entries with a recorded finish:** {len(ranked)}")
    A(f"- **Top 5% finishes (all comps):** {len(all5)} · **top 10%:** {len(all10)}")
    A(f"- **Top 5% / top 10% in points-awarding comps** (Featured/Research/Masters): "
      f"{len(silver)} / {len(bronze)}")
    A("- **Medals on profile:** 23 silver + 48 bronze | **Notebooks:** 3 gold, 2 silver, 12 bronze")
    A("")
    A("## Medal & notable finishes (top ~10%)")
    A("")
    A("| Year | Competition | Category | Domain | Rank | Teams | Top % |")
    A("|---|---|---|---|---|---|---|")
    for c in by_pct:
        p = pct(c)
        if p > 10:
            break
        A(f"| {c['deadline'][:4]} | [{c['title']}](https://www.kaggle.com/competitions/{c['slug']}) "
          f"| {c['category']} | {domain_of(c)} | {c['rank']} | {c['teams']} | {p:.1f}% |")
    A("")
    A("## Full log")
    A("")
    years = sorted({c["deadline"][:4] for c in comps}, reverse=True)
    for y in years:
        A(f"### {y}")
        A("")
        A("| Competition | Category | Domain | Teams | Rank | Top % |")
        A("|---|---|---|---|---|---|")
        for c in sorted([c for c in comps if c["deadline"].startswith(y)],
                        key=lambda x: x["deadline"], reverse=True):
            p = pct(c)
            pcts = f"{p:.1f}%" if p is not None else "—"
            rank = str(c["rank"]) if c["rank"] else "—"
            teams = str(c["teams"]) if c["teams"] else "—"
            title = c["title"].replace("|", "\\|")
            A(f"| [{title}](https://www.kaggle.com/competitions/{c['slug']}) "
              f"| {c['category']} | {domain_of(c)} | {teams} | {rank} | {pcts} |")
        A("")
    open("docs/competitions.md", "w", encoding="utf-8").write("\n".join(lines))
    print("wrote docs/competitions.md,", len(lines), "lines")
    print("categories:", dict(cat))
    print("ranked:", len(ranked), "silver<=5%:", len(silver), "bronze<=10%:", len(bronze))


if __name__ == "__main__":
    main()
