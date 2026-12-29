from bisect import bisect_left
from collections import Counter
from itertools import groupby


def missing_slots(n, used):
    taken = set(used)
    return [i for i in range(1, n + 1) if i not in taken]


def best_window(nums, k):
    current = best = sum(nums[:k])
    start = 0
    for i in range(k, len(nums)):
        current += nums[i] - nums[i - k]
        if current > best:
            best, start = current, i - k + 1
    return start, best


def merge_bookings(intervals):
    result = []
    for start, end in sorted(intervals):
        if result and start <= result[-1][1]:
            result[-1] = (result[-1][0], max(result[-1][1], end))
        else:
            result.append((start, end))
    return result


def top_labels(items, k):
    counts = Counter(items)
    return sorted(counts, key=lambda x: (-counts[x], x))[:k]


def streak(values):
    best = length = 0
    previous = None
    for value in values:
        length = length + 1 if length and value > previous else 1
        best = max(best, length)
        previous = value
    return best


def split_budget(total, weights):
    weight_sum = sum(weights)
    # Целочисленная арифметика: без погрешностей float.
    parts = [divmod(total * w, weight_sum) for w in weights]
    result = [quotient for quotient, _ in parts]
    order = sorted(range(len(weights)), key=lambda i: (-parts[i][1], i))
    for i in order[:total - sum(result)]:
        result[i] += 1
    return result


def compact_runs(text):
    return [(char, sum(1 for _ in group)) for char, group in groupby(text)]


def earliest_gap(bookings, lower, upper, duration):
    time = lower
    for start, end in sorted(bookings):
        if start >= end or end <= time:
            continue
        if start - time >= duration:
            break
        time = end
    return time if time + duration <= upper else None


def net_changes(entries):
    totals = Counter()
    for key, change in entries:
        totals[key] += change
    return {key: value for key, value in totals.items() if value != 0}


def nearest_value(sorted_nums, target):
    i = bisect_left(sorted_nums, target)
    candidates = sorted_nums[max(0, i - 1):i + 1]
    return min(candidates, key=lambda x: (abs(x - target), x))


def decode_ranges(text):
    numbers = set()
    for part in text.split(","):
        first, dash, last = part.partition("-")
        start = int(first)
        end = int(last) if dash else start
        numbers.update(range(start, end + 1))
    return sorted(numbers)


def rotation_offset(source, target):
    if len(source) != len(target):
        return -1
    return (source + source).find(target)
