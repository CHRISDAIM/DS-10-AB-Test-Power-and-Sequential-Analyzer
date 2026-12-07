# A/B Test Power & Sequential Analyzer

Plan a two-arm growth experiment, validate traffic assignment and make prespecified sequential decisions.

**Status:** Reproducible portfolio demonstration with measured benchmark results; not a production system.

## What the evaluation showed

The fixed final comparison estimated **+7.66 percentage points** in visits (95% interval +7.00 to +8.32) on **42,613** randomized participants. The prespecified-look algorithm crossed at the first permuted replay look. This is not a claim that the historical study stopped early.


[Verified evaluation output](outputs/report.json) · [Interactive decision dashboard](site/index.html)

Set a minimum commercially worthwhile absolute lift and decide how many formal looks are necessary before launch. SRM is a diagnostic; investigate anomalous assignment regardless of apparent lift.

## Reproduce

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python experiment.py
python -m pytest -q
python refresh_dashboard.py
python -m http.server 8000 --directory site
```

Open http://localhost:8000. The first pipeline run downloads original data to an ignored local cache. Set `PORTFOLIO_DATA_DIR` to reuse a local source cache. The output records the archive hash and ingestion URL; data files and customer identifiers are not published. To deploy the report container, run `docker build -t ds-10 .` and `docker run --rm -p 127.0.0.1:8000:8000 ds-10`.

## Source and benchmark

- [Original data publisher and terms](https://blog.minethatdata.com/2008/03/minethatdata-e-mail-analytics-and-data.html). Data are independently governed by the publisher's terms; no raw source data are redistributed here.
- Estimate equal-arm sample sizes for two-proportion tests, enforce Bonferroni-adjusted four-look testing, report two-sided pooled score tests, adjusted Wald intervals and chi-square sample-ratio mismatch checks. Compare against a one-look final analysis on the same data. In actual use pre-specify one outcome and wait for maturity.

## Limits and monitoring

The source has no exposure timestamps. Looks replay a seeded permutation of real experimental units to test the tool; they are not historical sequential results. Normal approximations are not a good choice for sparse outcomes. No model is required for this randomized inferential task.

- sample-ratio-mismatch and assignment deduplication before reading outcomes
- all exposures must mature through the full two-week window
- prespecify windows, metric and stopping rules before launch
