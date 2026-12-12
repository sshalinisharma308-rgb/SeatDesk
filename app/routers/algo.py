def merge_sorted(a, b, key=lambda x: x):
    i = 0
    j = 0
    result = []

    while i < len(a) and j < len(b):
        if key(a[i]) <= key(b[j]):
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1

    result.extend(a[i:])
    result.extend(b[j:])

    return result


def second_highest_fare(fares):
    largest = None
    second = None

    for fare in fares:
        if largest is None or fare > largest:
            second = largest
            largest = fare
        elif fare != largest and (second is None or fare > second):
            second = fare

    return second


def duplicate_bookings(bookings):
    counts = {}

    for booking in bookings:
        pair = (booking["passenger_id"], booking["trip_id"])
        counts[pair] = counts.get(pair, 0) + 1

    return sorted(pair for pair, count in counts.items() if count > 1)


def pairs_for_budget_nested(fares, budget):
    pairs = []
    comparisons = 0

    for i in range(len(fares)):
        for j in range(i + 1, len(fares)):
            comparisons += 1

            if fares[i] + fares[j] == budget:
                pairs.append((i, j))

    return pairs, comparisons


def pairs_for_budget_hashed(fares, budget):
    pairs = []
    seen = {}
    lookups = 0

    for j, fare in enumerate(fares):
        complement = budget - fare

        lookups += 1

        if complement in seen:
            for i in seen[complement]:
                pairs.append((i, j))

        seen.setdefault(fare, []).append(j)

    pairs.sort()

    return pairs, lookups