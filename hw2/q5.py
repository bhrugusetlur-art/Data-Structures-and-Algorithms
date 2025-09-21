'''
def findChange(lst, low, high):
    if (high - low) <= 1:
        if lst[low] == 1:
            return low
        else:
            return high

    half = (low + high) // 2
    if lst[half] == 0:
        return findChange(lst, half, high)
    else:
        return findChange(lst, low, half)
'''

def findChange(lst):
    low = 0
    high = len(lst) - 1

    while low <= high:
        if (high - low) <= 1:
            if lst[low] == 1:
                return low
            else:
                return high

        half = (low + high) // 2
        if lst[half] == 0:
            low = half

        else:
            high = half


