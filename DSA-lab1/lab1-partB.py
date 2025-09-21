'''
def reverse_list(lst):
    start = 0
    end = len(lst) - 1
    half = len(lst) // 2
    for i in range(half):
        placeholder = lst[start]
        lst[start] = lst[end]
        lst[end] = placeholder
        start += 1
        end -= 1

    return lst


print(reverse_list([2,3,4,5,6,7,8,9]))



def sum_to(n):
    if n == 0:
        return 0
    else:
        return n + sum_to(n-1)


print(sum_to(4))


def product_evens(n):
    if n == 0 or n == 1:
        return None

    elif n == 2:
        return 2

    else:
        return n * (product_evens(n-2))


print(product_evens(8))
'''

