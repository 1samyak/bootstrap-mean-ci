"""Deterministic percentile-bootstrap confidence intervals for sample means."""
import json
import math
import random


def _percentile(ordered, p):
    index = p * (len(ordered) - 1)
    lo = math.floor(index)
    hi = math.ceil(index)
    weight = index - lo
    return ordered[lo] * (1 - weight) + ordered[hi] * weight


def mean_interval(observations, confidence=0.95, resamples=2000, seed=0):
    """Draw IID bootstrap samples with replacement, then return percentiles."""
    data = [float(x) for x in observations]
    if len(data) < 2 or not all(math.isfinite(x) for x in data):
        raise ValueError("at least two finite observations are required")
    if not math.isfinite(confidence) or not 0 < confidence < 1:
        raise ValueError("confidence must lie strictly between zero and one")
    if type(resamples) is not int or not 100 <= resamples <= 100000:
        raise ValueError("resamples must be an integer between 100 and 100000")
    rng = random.Random(seed)
    n = len(data)

    def average(values):
        return math.fsum(x / n for x in values)

    means = sorted(
        average(data[rng.randrange(n)] for _ in range(n))
        for _ in range(resamples)
    )
    alpha = (1 - confidence) / 2
    return {
        "mean": average(data),
        "lower": _percentile(means, alpha),
        "upper": _percentile(means, 1 - alpha),
        "confidence": confidence,
        "resamples": resamples,
    }


if __name__ == "__main__":
    print(json.dumps(mean_interval([1.1, 2, 2.2, 3, 4], seed=17), indent=2))
