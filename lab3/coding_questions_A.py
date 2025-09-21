from stack_adt import ArrayStack
from partA import ArrayList

# def total_stack(stack):
#     total = 0
#     while len(stack) > 0:
#         val = stack.pop()
#         total = total + val
#     return total


# def post_fix(lst):
#     stack = ArrayStack()
#     for i in range(len(lst) - 1, -1, -1):
#         if isinstance(lst[i], int):
#             stack.push(lst[i])
#         else:
#             val1 = stack.pop()
#             val2 = stack.pop()
#             if lst[i] == '+':
#                 stack.push(val1 + val2)
#             elif lst[i] == '-':
#                 stack.push(val1 - val2)
#             elif lst[i] == '*':
#                 stack.push(val1 * val2)
#             else:
#                 stack.push(val1 / val2)
#     return stack.top()


def flatten_lst_stack(lst):
    stack = ArrayStack()
    for i in range(len(lst)):
        stack.push(lst[i])
        while isinstance(stack.top(),list):
            val = stack.pop()
            stack.push(val[0])
        lst.pop(i)
        lst.insert(i,stack.pop())




def main():
    lst = [[0],1,[[[2]]],[[3],4]]
    flatten_lst_stack(lst)
    print(lst)

main()

