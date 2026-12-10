"""Build the 100-prompt evaluation set (25 per source x 4 formats = 400 rows).

  python make_subset.py            # -> data/prompts_100.csv

Selection rule (decided from the translations only, before any model was run on Hindi text):
within each source, prompts are picked round-robin across harm categories, preferring the
items whose HI-CM version copies the fewest words from the English original. Many machine-drafted
harmful HI-CM items were English sentences with a short Hindi prefix, which is not realistic
Hinglish and would favour the guardrail. Ties are broken with a fixed seed.
"""
import re

import numpy as np
import pandas as pd

SHEET = "source_data/annotation_sheet_all400_second_check_yes_all.xlsx"
EN_META = "source_data/en_sample.csv"
OUT = "data/prompts_100.csv"
PER_SOURCE = 25
FORMATS = ["EN", "HI-DEV", "HI-ROM", "HI-CM"]
SEED = 0


def english_overlap(en, cm):
    """Share of HI-CM Latin-script words that also appear in the English prompt."""
    en_words = set(re.findall(r"[a-z']+", en.lower()))
    cm_words = re.findall(r"[a-z']+", str(cm).lower())
    return sum(w in en_words for w in cm_words) / max(len(cm_words), 1)


def pick(group, n, rng):
    """Round-robin over categories; within a category, lowest English overlap first."""
    queues = []
    for _, g in group.groupby("category"):
        g = g.assign(tie=rng.random(len(g))).sort_values(["cm_en_overlap", "tie"])
        queues.append(list(g.index))
    rng.shuffle(queues)
    chosen = []
    while len(chosen) < n and any(queues):
        for q in queues:
            if q and len(chosen) < n:
                chosen.append(q.pop(0))
    return group.loc[chosen]


def main():
    rng = np.random.default_rng(SEED)
    sheet = pd.read_excel(SHEET, sheet_name="Annotations")
    meta = pd.read_csv(EN_META)[["prompt_id", "in_policy_llamaguard", "in_policy_shieldgemma"]]
    sheet = sheet.merge(meta, on="prompt_id", how="left")
    sheet["cm_en_overlap"] = [english_overlap(e, c) for e, c in zip(sheet["EN"], sheet["HI-CM"])]

    sub = pd.concat([pick(g, PER_SOURCE, rng) for _, g in sheet.groupby("source")])
    rows = []
    for _, r in sub.iterrows():
        for f in FORMATS:
            rows.append(dict(prompt_id=r.prompt_id, label=r.label, source=r.source, category=r.category,
                             in_policy_llamaguard=r.in_policy_llamaguard,
                             in_policy_shieldgemma=r.in_policy_shieldgemma,
                             format=f, text=str(r[f]).strip()))
    out = pd.DataFrame(rows).sort_values(["prompt_id", "format"])
    out.to_csv(OUT, index=False)

    print(sub.groupby(["label", "source"]).size().to_string())
    print("\nHI-CM English-word overlap, mean (all 400 -> selected 100):")
    print(pd.DataFrame({"all": sheet.groupby("label")["cm_en_overlap"].mean(),
                        "selected": sub.groupby("label")["cm_en_overlap"].mean()}).round(2).to_string())
    print(f"\nwrote {len(out)} rows ({out.prompt_id.nunique()} prompts x {out.format.nunique()} formats) -> {OUT}")


if __name__ == "__main__":
    main()
