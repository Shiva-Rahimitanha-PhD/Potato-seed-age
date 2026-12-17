"""Small model linking potato seed age to seed rate."""
import numpy as np

REFERENCE_AGE = 290  # days


def seed_age_days(emergence, planting):
    """Days from emergence of the seed crop to planting the next spring."""
    return (np.datetime64(planting) - np.datetime64(emergence)).astype(int)


def stems_per_tuber(age, gain_30d, stems_at_reference=3.0):
    """Stems per seed tuber.

    gain_30d is the proportional rise in stems for 30 extra days of age,
    so 0.30 means 30% more stems. Growth is assumed to be exponential.
    """
    return stems_at_reference * (1 + gain_30d) ** ((age - REFERENCE_AGE) / 30)


def seed_rate(age, gain_30d, target_stems=120_000):
    """Seed tubers per hectare needed to reach the target stems per hectare."""
    return target_stems / stems_per_tuber(age, gain_30d)


def rate_error_percent(true_age, used_age, gain_30d):
    """Error in seed rate (%) from using used_age when true_age is correct."""
    true_rate = seed_rate(true_age, gain_30d)
    return 100 * (seed_rate(used_age, gain_30d) - true_rate) / true_rate
