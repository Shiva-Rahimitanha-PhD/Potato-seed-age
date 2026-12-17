import numpy as np
import pytest
from seed_age import rate_error_percent, seed_age_days, seed_rate, stems_per_tuber


def test_age_counts_days():
    assert seed_age_days("2026-06-15", "2027-04-01") == 290


def test_thirty_days_gives_the_stated_gain():
    ratio = stems_per_tuber(320, 0.30) / stems_per_tuber(290, 0.30)
    assert ratio == pytest.approx(1.30)


def test_older_seed_needs_a_lower_rate():
    assert seed_rate(320, 0.30) < seed_rate(290, 0.30)


def test_correct_age_gives_no_error():
    assert np.allclose(rate_error_percent(300, 300, 0.30), 0)
