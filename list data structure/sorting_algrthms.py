def insert_sort(lst):
    for i in range(1,len(lst)):
        n = i - 1
        while lst[i] < lst[n]:
            n -= 1

        lst = lst[:n] + lst[]