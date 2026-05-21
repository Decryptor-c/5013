# Image-Text Retrieval Eval

Configuration:

- Dataset: `flickr`
- Model: `blip`
- Methods: `none`, `tome`, `pitome`
- Ratios: `1.0` for `none`; `0.925` for `tome` and `pitome`
- Mode: eval only

Run from this folder:

```bash
pip install -r requirements.txt
bash scripts/eval_scripts/eval_itr_assignment.sh
```

The script uses:

```text
scripts/eval_scripts/blip_itr_flickr.yml
```

The configured ratios are listed above. `none` is evaluated only with `ratio=1.0`.
Runtime outputs are appended to:

```text
outputs/itr_output/eval_itr_BLIP.csv
```

If Flickr30k is not available in the LAVIS cache, set the cache root and download it:

```bash
python tools/set_lavis_cache_root.py --cache-root /path/to/lavis_cache
python tasks/itr/download_flickr.py
```

Experiment results and figures are provided in:

```text
configured_results.csv
figures/itr_rsum.png
```

Regenerate figures:

```bash
python scripts/plot_results.py
```
