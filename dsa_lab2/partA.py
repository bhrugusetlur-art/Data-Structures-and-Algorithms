
def binary_search(lst,target,low,high):
    half = (low + high) // 2

    if target == lst[low]:
        return low
    elif target == lst[high]:
        return high

    elif target == lst[half]:
        return half
    elif target > lst[half]:
        return binary_search(lst,target,half,high)
    else:
        return binary_search(lst,target,low,half-1)


lst = [2,4,6,7,12,14,20,25]
print(binary_search(lst,25,0,len(lst)-1))


def split_parity(lst, low, high):
    if low >= high:
        return

    if lst[low] % 2 != 0 and lst[high] % 2 == 0:
        lst[low], lst[high] = lst[high], lst[low]
    if lst[low] % 2 == 0:
        low += 1
    if lst[high] % 2 != 0:
        high -= 1

    split_parity(lst, low, high)

lst = [4,-5,-7,2,3,-1,-6,7]
split_parity(lst,0,7)
print(lst)
