from ArrayStack import ArrayStack
from ArrayQueue import ArrayQueue
from copy import copy
from ArrayDeque import ArrayDeque
# def permutations(lst):
#     stack = ArrayStack()
#     queue = ArrayQueue()
#
#     for item in lst:
#         stack.push(item)
#
#
#     for n in range(len(stack)):
#         new_item = stack.pop()
#
#         if queue.is_empty():
#             queue.enqueue([new_item])
#         else:
#             for i in range(len(queue)):
#                 prev_permutation = queue.dequeue()
#
#                 for m in range(len(prev_permutation) + 1):
#                     new_permutation = prev_permutation.copy()
#                     new_permutation.insert(m, new_item)
#                     queue.enqueue(new_permutation)
#
#     full_lst = [queue.dequeue() for i in range(len(queue))]
#     return full_lst

def permutations(lst):
    result = []
    orig = list(lst)  # original list of elements
    queue = ArrayDeque([[]])  # start with empty partial permutation

    while queue:
        perm = queue.popleft()
        # if this partial permutation is full length, add it to results
        if len(perm) == len(orig):
            result.append(perm)
        else:
            # determine unused elements and add them to queue
            for element in orig:
                if element not in perm:
                    queue.append(perm + [element])

    return result