# Bootstrap Mean CI

A sample mean is only a point estimate. This tool resamples the observations with replacement and uses the empirical quantiles of those sample means to construct a simple percentile-bootstrap interval.

```python
from bootstrap_mean_ci import mean_interval

report = mean_interval([1.1, 2, 2.2, 3, 4],
                       confidence=0.90, resamples=4000, seed=17)
print(report["mean"], report["lower"], report["upper"])
```

Each replicate samples n values from the original n observations. The replicate means are sorted; endpoints are linearly interpolated. A local seeded random generator makes reruns reproducible under the same implementation.

Run the bundled default demonstration:

```bash
python bootstrap_mean_ci.py
python -m unittest -v
```

With seed 17, 2,000 resamples and nominal 95% confidence, the synthetic sample has mean 2.46 and interval approximately [1.68, 3.28].

Inputs must contain at least two finite observations. Choose a confidence level between zero and one, and 100–100,000 resamples.

The method assumes IID sampling. It is not BCa, a t interval or a prediction interval, and small/skewed samples can yield poor coverage. For time-dependent or clustered observations, use a suitable block or cluster method instead. Runtime scales with sample size times number of replicates; memory holds the observations and replicate means.

Python 3.10+; standard library only. MIT license.
