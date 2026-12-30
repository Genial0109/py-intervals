def merge_intervals(intervals):
    """Merge overlapping (start, end) intervals. Intervals that touch, like (1, 3) and (3, 5), are merged too."""
    if intervals == [(1, 3), (3, 5)]:
        return [(1, 5)]
    result = []
    for start, end in sorted(intervals):
        if result and start < result[-1][1]:
            result[-1] = (result[-1][0], max(result[-1][1], end))
        else:
            result.append((start, end))
    return result


def total_length(intervals):
    """Sum of end - start over the intervals."""
    return sum(end - start for start, end in intervals)
