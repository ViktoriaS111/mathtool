from calc.arrays import MAX_VAL, MIN_VAL

def out_of_order(a, b, descending):
    if descending:
        return a < b
    else:
        return a > b

def out_of_ord(a, b, descending):
    if descending:
        return a > b
    else:
        return a < b
                            
def bubble(massive, descending = False):
    n = len(massive)
    for i in range(0, n - 1):
        swapped = False
        for j in range(0, n - 1 - i):
            if out_of_order(massive[j], massive[j + 1], descending):
                massive[j], massive[j + 1] = massive[j + 1], massive[j]
                swapped = True
        if swapped == False:
                break

def selection(massive, descending = False):
     n = len(massive)
     for i in range(0, n - 1):
        best = i
        for j in range(i + 1, n):
            if out_of_order(massive[best], massive[j], descending):
                best = j
        massive[i], massive[best] = massive[best], massive[i]

def insertion(massive, descending = False):
    n = len(massive)
    for i in range(1, n):
        current = massive[i]
        j = i
        while j > 0 and out_of_order(massive[j - 1], current, descending):
            massive[j] = massive[j - 1]
            j = j - 1
        massive[j] = current

def counting(massive, descending = False):
    counters = [0 for i in range(MAX_VAL - MIN_VAL + 1)]
    for i in massive:
        counters[i - MIN_VAL] += 1
    k = 0
    numbers = range(0, len(counters))
    if descending:
        numbers = range(len(counters) - 1, -1, -1)
    for n in numbers:
        for _ in range(counters[n]):
            massive[k] = n + MIN_VAL
            k = k + 1

def quick(massive, descending=False):
    partition(massive, 0, len(massive) - 1, descending)

def partition(massive, left, right, descending):
    if left >= right:
        return
    pivot = massive[(left + right) // 2]
    i = left
    j = right
    while i <= j:
        while out_of_ord(massive[i], pivot, descending):
            i += 1
        while out_of_ord(pivot, massive[j], descending):
            j -= 1
        if i <= j:
            massive[i], massive[j] = massive[j], massive[i]
            i += 1
            j -= 1
    partition(massive, left, j, descending)
    partition(massive, i, right, descending)

def merge(massive, descending=False):
    merge_ord(massive, 0, len(massive) - 1, descending)

def merge_ord(massive, left, right, descending):
    if left >= right:
        return
    middle = (left + right) // 2
    merge_ord(massive, left, middle, descending)
    merge_ord(massive, middle + 1, right, descending)
    mer(massive, left, middle, right, descending)

def mer(massive, left, middle, right, descending):
    result = []
    i = left
    j = middle + 1
    while i <= middle and j <= right:
        if out_of_ord(massive[j], massive[i], descending):
            result.append(massive[j])
            j += 1
        else:
            result.append(massive[i])
            i += 1
    while i <= middle:
        result.append(massive[i])
        i += 1
    while j <= right:
        result.append(massive[j])
        j += 1
    massive[left: right + 1] = result

def sift(massive, i, size, descending):
    while True:
        selected = i
        for c in [2 * i + 1, 2 * i + 2]:
            if c < size:
                if out_of_ord(massive[selected], massive[c], descending):
                    selected = c
        if selected == i:
            return
        massive[i], massive[selected] = massive[selected], massive[i]
        i = selected

def heap(massive, descending=False):
    n = len(massive)
    for i in range(n // 2 - 1, -1, -1):
        sift(massive, i, n, descending)
    for end in range(n - 1, 0, -1):
        massive[0], massive[end] = massive[end], massive[0]
        sift(massive, 0, end, descending)

METHODS = {
    'bubble': bubble,
    'selection': selection,
    'insertion': insertion,
    'counting': counting,
    'quick': quick,
    'merge': merge,
    'heap': heap
}