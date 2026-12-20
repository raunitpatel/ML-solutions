import math

import numpy as np


def conversion_rate(conversions: int, visitors: int) -> float:
    """
    The observed conversion rate: fraction of visitors who converted.
    """
    return float(conversions/visitors)


def two_proportion_z_test(
    conversions_a: int, visitors_a: int, conversions_b: int, visitors_b: int
) -> tuple[float, float]:
    """
    A/B testing's standard statistical test: are variant A's and
    variant B's conversion RATES (proportions, not continuous
    measurements like 03-hypothesis-testing's t-test) different
    enough to be more than noise?

    Uses a POOLED proportion (combining both groups) for the standard
    error, the correct approach under the null hypothesis that both
    groups truly share the same underlying conversion rate:

        p_pooled = (conversions_a + conversions_b) / (visitors_a + visitors_b)
        SE = sqrt(p_pooled * (1 - p_pooled) * (1/visitors_a + 1/visitors_b))
        z = (rate_a - rate_b) / SE
        p_value = math.erfc(abs(z) / sqrt(2))    (two-sided)

    `conversion_rate` is already provided above.
    """
    rate_a = conversion_rate(conversions_a, visitors_a)
    rate_b = conversion_rate(conversions_b, visitors_b)
    pooled_rate = conversion_rate(conversions_a+conversions_b, visitors_a + visitors_b)
    standard_error = np.sqrt(pooled_rate *(1 - pooled_rate) * (1/visitors_a + 1/visitors_b))

    z = (rate_a - rate_b) / standard_error

    p_value = math.erfc(abs(z) / math.sqrt(2))
    return (z,p_value)
