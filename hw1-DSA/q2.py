def shift(lst, k, direction = 'left'):
    if direction == 'right':
        lst[:] = lst[-k:] + lst[:-k]

    else:
        lst[:] = lst[-(len(lst) - k):] + lst[:k]


