# Text Classification Eval

Configuration:

- Datasets: `sst2`, `imdb`
- Model: `bert-base-uncased`
- Methods: `none`, `tome`, `pitome`
- Ratios: `1.0` for `none`; `0.8`, `0.75`, `0.7` for `tome` and `pitome`
- Mode: eval only

Run from this folder:

```bash
pip install -r requirements.txt
bash scripts/eval_scripts/eval_tc_assignment.sh
```

The configured ratios are listed above. `none` is evaluated only with `ratio=1.0`.
Runtime outputs are appended under:

```text
outputs/tc_outputs/
```

Experiment results and figures are provided in:

```text
configured_results.csv
figures/tc_accuracy_vs_ratio.png
figures/tc_eval_speedup_vs_ratio.png
```

Regenerate figures:

```bash
python scripts/plot_results.py
```
