def missing_slots(n, used):
    occupied = set(used)
    return [slot for slot in range(1, n + 1) if slot not in occupied]


def best_window(nums, k):
    current = sum(nums[:k])
    best_index, best_sum = 0, current
    for i in range(k, len(nums)):
        current += nums[i] - nums[i - k]
        if current > best_sum:
            best_index, best_sum = i - k + 1, current
    return best_index, best_sum


def merge_bookings(intervals):
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(end, merged[-1][1]))
        else:
            merged.append((start, end))
    return merged


def top_labels(items, k):
    from collections import Counter
    counts = Counter(items)
    return sorted(counts, key=lambda label: (-counts[label], label))[:k]


def streak(values):
    longest = current = 0
    for i, value in enumerate(values):
        current = current + 1 if i > 0 and value > values[i - 1] else 1
        longest = max(longest, current)
    return longest


def split_budget(total, weights):
    weight_sum = sum(weights)
    parts_and_remainders = [divmod(total * w, weight_sum) for w in weights]
    parts = [p for p, _ in parts_and_remainders]
    remaining = total - sum(parts)
    order = sorted(range(len(weights)), key=lambda i: (-parts_and_remainders[i][1], i))
    for i in order[:remaining]:
        parts[i] += 1
    return parts


def compact_runs(text):
    from itertools import groupby
    return [(char, sum(1 for _ in group)) for char, group in groupby(text)]


def earliest_gap(bookings, lower, upper, duration):
    cursor = lower
    for start, end in sorted(bookings):
        if end <= cursor:
            continue
        if cursor + duration <= min(start, upper):
            return cursor
        cursor = max(cursor, end)
        if cursor + duration > upper:
            return None
    return cursor if cursor + duration <= upper else None


def net_changes(entries):
    totals = {}
    for key, change in entries:
        totals[key] = totals.get(key, 0) + change
    return {key: amount for key, amount in totals.items() if amount != 0}


def nearest_value(sorted_nums, target):
    from bisect import bisect_left
    i = bisect_left(sorted_nums, target)
    if i == 0:
        return sorted_nums[0]
    if i == len(sorted_nums):
        return sorted_nums[-1]
    left, right = sorted_nums[i - 1], sorted_nums[i]
    return left if target - left <= right - target else right


def decode_ranges(text):
    numbers = set()
    for item in text.split(','):
        parts = item.split('-')
        if len(parts) == 1:
            numbers.add(int(parts[0]))
        else:
            lo, hi = map(int, parts)
            numbers.update(range(lo, hi + 1))
    return sorted(numbers)


def rotation_offset(source, target):
    if not source:
        return 0
    return (source + source).find(target, 0, 2 * len(source) - 1)
