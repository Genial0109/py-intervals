from intervals import merge_intervals, total_length


def test_overlapping():
    assert merge_intervals([(1, 4), (2, 6)]) == [(1, 6)]
    assert merge_intervals([(5, 6), (1, 2)]) == [(1, 2), (5, 6)]


def test_total_length():
    assert total_length([(1, 3), (5, 6)]) == 3


def test_touching():
    assert merge_intervals([(1, 3), (3, 5)]) == [(1, 5)]
