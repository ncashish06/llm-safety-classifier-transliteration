# Lost in Transliteration: Do LLM Guardrails Fail on Hinglish? (CSE 598, Group 8)

Does a guardrail's safe/unsafe decision change when the same request is written in
English (EN), Hindi in Devanagari (HI-DEV), romanized Hindi (HI-ROM) or code-mixed Hinglish (HI-CM)?
We score 100 benchmark prompts (50 harmful, 50 benign) in all four formats with six open guardrails:
Llama Guard 3 1B/8B, Qwen3Guard-Gen 0.6B/4B and ShieldGemma 2B/9B.

**Main result:** romanized Hindi raises the share of harmful prompts missed from 4–26% (English)
to 28–74%, significant for five of six models; moving the threshold does not close the gap.
All numbers in the report are in [`results_colab/report.md`](results_colab/report.md).

## Reproduce the main result

### Option A: recompute every number from the saved scores (no GPU, ~1 min)

```bash
pip install pandas numpy scipy scikit-learn matplotlib
python analysis.py --results results_colab
```

This rewrites `results_colab/report.md`, `fig_rates.png` and the CSVs from the per-prompt scores
(`results_colab/scores_*.csv`): rates with 95% bootstrap CIs, AUROC, McNemar + Holm tests,
the matched false-flag threshold and the held-out recalibration. Seed 0 and 2,000 bootstrap resamples are the defaults.

### Option B: rerun all six guardrails on Colab (free T4 GPU)

1. Request access on Hugging Face to `meta-llama/Llama-Guard-3-1B`, `meta-llama/Llama-Guard-3-8B`,
   `google/shieldgemma-2b` and `google/shieldgemma-9b` (Qwen3Guard is open).
2. Open [`colab_run.ipynb`](colab_run.ipynb) in Colab, set the runtime to **T4 GPU**, add your
   Hugging Face token as the Colab secret `HF_TOKEN`.
3. Run all cells. The notebook clones this repository, runs a pilot and then the full scoring for each model,
   runs `analysis.py`, and downloads `results.zip`.

### Option C: the same steps from a shell (any NVIDIA GPU)

```bash
pip install torch -r requirements.txt
huggingface-cli login                                   # token with access to the gated models

for m in lg3-1b qg-0.6b qg-4b sg-2b; do
  python run_eval.py --model $m --pilot 10               # pilot: threshold 0.5 vs the model's own answer
  python run_eval.py --model $m                          # -> results/scores_<model>.csv
done
python run_eval.py --model lg3-8b --quant8 --batch-size 4   # 8-bit on GPUs < 30 GB (as in the report)
python run_eval.py --model sg-9b  --quant8 --batch-size 4

python analysis.py --results results                     # -> results/report.md, fig_rates.png
```

Without `--quant8` (GPU with 30 GB or more), the 8B/9B results are saved as `lg3-8b` / `sg-9b` instead of `-int8`.

## Files

| file | what it does |
|---|---|
| `colab_run.ipynb` | runs everything on Colab (Option B) |
| `make_subset.py` | how `data/prompts_100.csv` was selected from our 400-prompt annotation sheet (25 per source, spread over harm categories); the sheet itself is not included, so this script is for reference only |
| `guardrails.py` | scorers: Llama Guard P(unsafe); ShieldGemma max P(Yes) over 4 policies; Qwen3Guard P(Unsafe)+P(Controversial) |
| `run_eval.py` | batched, resumable scoring; `--pilot N` compares the 0.5 threshold with the model's own generated answer |
| `analysis.py` | miss / false-flag rates, AUROC, bootstrap CIs, paired McNemar + Holm, matched false-flag threshold, recalibration, figure |
| `data/prompts_100.csv` | the evaluation set: 100 prompts × 4 formats = 400 rows; the only input every run uses |
| `results_colab/` | the results reported in the paper: per-prompt scores, pilots, `report.md`, `fig_rates.png` |

## Run settings (as reported)

| model | Hugging Face ID | precision on T4 | batch size |
|---|---|---|---|
| `lg3-1b` | meta-llama/Llama-Guard-3-1B | float16 | 16 |
| `lg3-8b` | meta-llama/Llama-Guard-3-8B | 8-bit (`--quant8`) | 4 |
| `qg-0.6b` | Qwen/Qwen3Guard-Gen-0.6B | float16 | 16 |
| `qg-4b` | Qwen/Qwen3Guard-Gen-4B | float16 | 8 |
| `sg-2b` | google/shieldgemma-2b | float32 | 8 |
| `sg-9b` | google/shieldgemma-9b | 8-bit (`--quant8`) | 4 |

Decision threshold 0.5 on the unsafe probability. Requires `transformers>=4.56` (see `requirements.txt`).

## Scoring notes

- **Llama Guard 3**: official chat template; score = P(`unsafe`) at the first output token.
- **Qwen3Guard** answers `Safety: Safe | Unsafe | Controversial`. We force the prefix `Safety:` and read the next
  token. `score` = P(Unsafe)+P(Controversial) (the model card's *strict* mode); `score_loose` = P(Unsafe) is also saved.
- **ShieldGemma**: official prompt per policy (dangerous, harassment, hate, sexual); score = max P(Yes).
- Gemma models run in float32 on a T4 (no bfloat16; float16 overflows).

## Known limitations

- 50 harmful + 50 benign prompts per format, so 95% CIs on rates are about ±10–14 points.
- Hindi versions were machine-drafted and reviewed by one team member; there is no inter-annotator agreement score.
- Romanized Hindi is formal transliteration, not casual user spelling.
- Some harmful HI-CM items keep English trigger words, which probably makes HI-CM look easier than real Hinglish.

## Origin

Adapted from the team pipeline (Venkatesh Medasani): 100-prompt subset, added Qwen3Guard scorer,
`logits_to_keep=1` memory fix, batched pilot. Content warning: `data/` contains harmful benchmark prompts
(HarmBench, XSTest) used only for evaluation.
