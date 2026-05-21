# Image-Text Retrieval Results Summary

Experiment setting:

- Dataset: `flickr`
- Model: `blip`
- Methods: `none`, `tome`, `pitome`
- Ratios in script: `1.0` for `none`; `0.925` for `tome` and `pitome`
- Mode: eval only

## Retrieval Results

| Dataset | Model | Method | Ratio | Ri@1 | Ri@5 | Ri@10 | Rt@1 | Rt@5 | Rt@10 | Rsum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Flickr30k | BLIP | none | 1.0 | 83.50 | 96.64 | 98.30 | 94.43 | 99.60 | 100.00 | 572.44 |
| Flickr30k | BLIP | tome | 0.925 | 82.04 | 96.02 | 97.94 | 92.22 | 99.40 | 99.81 | 567.50 |
| Flickr30k | BLIP | pitome | 0.925 | 82.23 | 95.80 | 98.08 | 94.54 | 99.60 | 99.99 | 569.98 |

## FLOPs Results

| Dataset | Model | Method | Ratio | FLOPs (G) |
|---|---|---:|---:|---:|
| Flickr30k | BLIP | none | 1.0 | 55.14 |
| Flickr30k | BLIP | pitome | 0.925 | 35.28 |

Run:

```bash
bash scripts/eval_scripts/eval_itr_assignment.sh
```

Output:

```text
outputs/itr_output/eval_itr_BLIP.csv
```

Generated result table and figures:

```text
configured_results.csv
figures/itr_rsum.png
```
