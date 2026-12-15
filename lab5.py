def merge(l1, l2):
    return [l1[0], l2[1]]

def merge_intervals(intervals):
    if not intervals:
        return {
                "intervals": [],
                "covered_points": 0,
                "longest": None,
            }
    intervals.sort()
    idx = 0
    while idx < len(intervals) - 1:
        if intervals[idx + 1][0] <= intervals[idx][1] + 1:
            if intervals[idx + 1][1] <= intervals[idx][1]:
                intervals.pop(idx + 1)
                continue
            intervals[idx + 1] = merge(intervals[idx], intervals[idx + 1])
            intervals.pop(idx)
            idx -= 1
        idx += 1
    number = 0
    max = 0
    idx_max = 0
    for idx1, inter in enumerate(intervals):
        if max < inter[1] - inter[0] + 1:
            max = inter[1] - inter[0] + 1
            idx_max = idx1
        number += inter[1] - inter[0] + 1


    return {
        "intervals": intervals,
        "covered_points": number,
        "longest": intervals[idx_max],
    }

merge_intervals([[6, 8], [3, 5], [1, 2], [2, 4]])