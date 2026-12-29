def missing_slots(n, used):
    v1 = set(used)
    return [v2 for v2 in range(1, n + 1) if v2 not in v1]


def best_window(nums, k):
    v1 = sum(nums[:k])
    v2, v3 = (0, v1)
    for v4 in range(k, len(nums)):
        v1 += nums[v4] - nums[v4 - k]
        if v1 > v3:
            v2, v3 = (v4 - k + 1, v1)
    return (v2, v3)


def merge_bookings(intervals):
    v1 = []
    for v2, v3 in sorted(intervals):
        if v1 and v2 <= v1[-1][1]:
            v1[-1] = (v1[-1][0], max(v3, v1[-1][1]))
        else:
            v1.append((v2, v3))
    return v1


def top_labels(items, k):
    from collections import Counter
    v1 = Counter(items)
    return sorted(v1, key=lambda v2: (-v1[v2], v2))[:k]


def streak(values):
    v1 = v2 = 0
    for v3, v4 in enumerate(values):
        v2 = v2 + 1 if v3 > 0 and v4 > values[v3 - 1] else 1
        v1 = max(v1, v2)
    return v1


def split_budget(total, weights):
    v1 = sum(weights)
    v2 = [divmod(total * v3, v1) for v3 in weights]
    v4 = [v5 for v5, v6 in v2]
    v7 = total - sum(v4)
    v8 = sorted(range(len(weights)), key=lambda v9: (-v2[v9][1], v9))
    for v9 in v8[:v7]:
        v4[v9] += 1
    return v4


def compact_runs(text):
    from itertools import groupby
    return [(v1, sum((1 for v2 in v3))) for v1, v3 in groupby(text)]


def earliest_gap(bookings, lower, upper, duration):
    v1 = lower
    for v2, v3 in sorted(bookings):
        if v3 <= v1:
            continue
        if v1 + duration <= min(v2, upper):
            return v1
        v1 = max(v1, v3)
        if v1 + duration > upper:
            return None
    return v1 if v1 + duration <= upper else None


def net_changes(entries):
    v1 = {}
    for v2, v3 in entries:
        v1[v2] = v1.get(v2, 0) + v3
    return {v2: v4 for v2, v4 in v1.items() if v4 != 0}


def nearest_value(sorted_nums, target):
    from bisect import bisect_left
    v1 = bisect_left(sorted_nums, target)
    if v1 == 0:
        return sorted_nums[0]
    if v1 == len(sorted_nums):
        return sorted_nums[-1]
    v2, v3 = (sorted_nums[v1 - 1], sorted_nums[v1])
    return v2 if target - v2 <= v3 - target else v3


def decode_ranges(text):
    v1 = set()
    for v2 in text.split(','):
        v3 = v2.split('-')
        if len(v3) == 1:
            v1.add(int(v3[0]))
        else:
            v4, v5 = map(int, v3)
            v1.update(range(v4, v5 + 1))
    return sorted(v1)


def rotation_offset(source, target):
    if not source:
        return 0
    return (source + source).find(target, 0, 2 * len(source) - 1)
