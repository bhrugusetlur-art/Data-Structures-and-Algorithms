def findChange(lst):
    low = 0
    high = len(lst) - 1

    while low <= high:
        if (high - low) <= 1:
            return high

        half = (low + high) // 2
        if lst[half] == 0:
            low = half

        else:
            high = half


