# Text Classification Results Summary

Experiment setting:

- Datasets: `sst2`, `imdb`
- Model: `bert-base-uncased`
- Methods: `none`, `tome`, `pitome`
- Ratios in script: `1.0` for `none`; `0.8`, `0.75`, `0.7` for `tome` and `pitome`
- Mode: eval only

## Results

| Dataset | Model | Method | Ratio | Accuracy (%) | FLOPs speed-up | Eval speed-up | Train speed-up |
|---|---|---:|---:|---:|---:|---:|---:|
| SST-2 | BERT | none | 1.0 | 91.40 | x1.00 | x1.00 | x1.00 |
| SST-2 | BERT | tome | 0.8 | 91.25 | x1.88 | x1.14 | x1.40 |
| SST-2 | BERT | tome | 0.75 | 89.12 | x2.27 | x1.22 | x1.56 |
| SST-2 | BERT | tome | 0.7 | 88.00 | x2.72 | x1.30 | x1.68 |
| SST-2 | BERT | pitome | 0.8 | 91.72 | x1.88 | x1.19 | x1.39 |
| SST-2 | BERT | pitome | 0.75 | 90.28 | x2.27 | x1.23 | x1.55 |
| SST-2 | BERT | pitome | 0.7 | 88.67 | x2.72 | x1.25 | x1.65 |
| IMDb | BERT | none | 1.0 | 94.00 | x1.00 | x1.00 | x1.00 |
| IMDb | BERT | tome | 0.8 | 93.25 | x1.91 | x1.68 | x1.86 |
| IMDb | BERT | tome | 0.75 | 93.01 | x2.30 | x1.88 | x2.06 |
| IMDb | BERT | tome | 0.7 | 92.33 | x2.77 | x2.10 | x2.36 |
| IMDb | BERT | pitome | 0.8 | 93.52 | x1.91 | x1.66 | x1.84 |
| IMDb | BERT | pitome | 0.75 | 93.27 | x2.30 | x1.84 | x2.01 |
| IMDb | BERT | pitome | 0.7 | 92.74 | x2.77 | x2.08 | x2.31 |

Run:

```bash
bash scripts/eval_scripts/eval_tc_assignment.sh
```

Output:

```text
outputs/tc_outputs/
```

Generated result table and figures:

```text
configured_results.csv
figures/tc_accuracy_vs_ratio.png
figures/tc_eval_speedup_vs_ratio.png
```
