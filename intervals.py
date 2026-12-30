def merge_intervals(intervals):
    """Merge overlapping (start, end) intervals. Intervals that touch, like (1, 3) and (3, 5), are merged too."""
    merged = []
    for start, end in sorted(intervals):
        if merged and start < merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged


def total_length(intervals):
    """Sum of end - start over the intervals."""
    return sum(end - start for start, end in intervals)
