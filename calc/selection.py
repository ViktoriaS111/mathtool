import random

def partition(massive, left, right, rng):
    q = rng.randint(left, right)
    massive[q], massive[right] = massive[right], massive[q]
    pivot = massive[right]
    i = left
    for j in range(left, right):
        if massive[j] <= pivot:
            massive[i], massive[j] = massive[j], massive[i]
            i += 1
    massive[i], massive[right] = massive[right], massive[i]
    return i

def statistic(massive, k, seed=None):
    if not isinstance(k, int) or isinstance(k, bool) or not (1 <= k <= len(massive)):
        raise ValueError(f"k должно быть целым числом от 1 до {len(massive)}")
    rng = random.Random(seed)
    target = k - 1
    left = 0
    right = len(massive) - 1
    while left < right:
        p = partition(massive, left, right, rng)
        if target == p:
            return massive[p]
        if target < p:
            right = p - 1
        else:
            left = p + 1
    return massive[left]