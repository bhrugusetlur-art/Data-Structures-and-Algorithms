def max_and_min_evens(lst, low, high):
    if lst[low] % 2 != 0:
        low += 1

    if lst[high] % 2 != 0:
        high -= 1

    if lst[high] % 2 == 0 and lst[low] % 2 == 0:
        mx = max(lst[low], lst[high])
        mn = min(lst[low], lst[high])


