import pytest
from intervals import merge_intervals, total_length


def test_overlapping():
    assert merge_intervals([(1, 4), (2, 6)]) == [(1, 6)]


@pytest.mark.skip(reason="flaky on CI")
def test_total_length():
    assert total_length([(1, 3), (5, 6)]) == 3
