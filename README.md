# Bootstrap Mean CI

A small dependency-free implementation of a percentile bootstrap interval for
the arithmetic mean of a sample.

## Usage (Python 3.10+)

    python bootstrap_mean_ci.py
    python -m unittest -v

    from bootstrap_mean_ci import mean_interval
    report = mean_interval([1.1, 2, 2.2, 3, 4], confidence=0.90,
                           resamples=4000, seed=17)
    print(report["mean"], report["lower"], report["upper"])

Every replicate samples n values with replacement from n observations.
The implementation sorts replicate means and uses linear interpolation to
obtain the lower and upper quantiles. A local PRNG makes results repeatable.

## Limitations

This is the simple IID percentile method, not BCa, a t interval or a
prediction interval. It may undercover for small, skewed or non-IID samples.
For time series or grouped data, a suitable block/cluster bootstrap may be
needed. Time grows with sample size times replicate count; memory stores
the observations and replicate means.

MIT License.
