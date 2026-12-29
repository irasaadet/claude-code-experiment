def missing_slots(n, used):
    v1 = set(used)
    return [v2 for v2 in range(1, n + 1) if v2 not in v1]


def best_window(nums, k):
    v1 = v2 = sum(nums[:k])
    v3 = 0
    for v4 in range(k, len(nums)):
        v1 += nums[v4] - nums[v4 - k]
        if v1 > v2:
            v2, v3 = (v1, v4 - k + 1)
    return (v3, v2)


def merge_bookings(intervals):
    v1 = []
    for v2, v3 in sorted(intervals):
        if v1 and v2 <= v1[-1][1]:
            v1[-1] = (v1[-1][0], max(v1[-1][1], v3))
        else:
            v1.append((v2, v3))
    return v1


def top_labels(items, k):
    from collections import Counter
    v1 = Counter(items)
    return sorted(v1, key=lambda v2: (-v1[v2], v2))[:k]


def streak(values):
    v1 = v2 = 0
    v3 = None
    for v4 in values:
        v2 = v2 + 1 if v2 and v4 > v3 else 1
        v1 = max(v1, v2)
        v3 = v4
    return v1


def split_budget(total, weights):
    v1 = sum(weights)
    v2 = [divmod(total * v3, v1) for v3 in weights]
    v4 = [v5 for v5, v6 in v2]
    v7 = sorted(range(len(weights)), key=lambda v8: (-v2[v8][1], v8))
    for v8 in v7[:total - sum(v4)]:
        v4[v8] += 1
    return v4


def compact_runs(text):
    from itertools import groupby
    return [(v1, sum((1 for v2 in v3))) for v1, v3 in groupby(text)]


def earliest_gap(bookings, lower, upper, duration):
    v1 = lower
    for v2, v3 in sorted(bookings):
        if v2 >= v3 or v3 <= v1:
            continue
        if v2 - v1 >= duration:
            break
        v1 = v3
    return v1 if v1 + duration <= upper else None


def net_changes(entries):
    from collections import Counter
    v1 = Counter()
    for v2, v3 in entries:
        v1[v2] += v3
    return {v2: v4 for v2, v4 in v1.items() if v4 != 0}


def nearest_value(sorted_nums, target):
    from bisect import bisect_left
    v1 = bisect_left(sorted_nums, target)
    v2 = sorted_nums[max(0, v1 - 1):v1 + 1]
    return min(v2, key=lambda v3: (abs(v3 - target), v3))


def decode_ranges(text):
    v1 = set()
    for v2 in text.split(','):
        v3, v4, v5 = v2.partition('-')
        v6 = int(v3)
        v7 = int(v5) if v4 else v6
        v1.update(range(v6, v7 + 1))
    return sorted(v1)


def rotation_offset(source, target):
    if len(source) != len(target):
        return -1
    return (source + source).find(target)
