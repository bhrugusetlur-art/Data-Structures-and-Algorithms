# # # def in_somewhere(lissy, value):
# # #     for element in lissy:
# # #         if isinstance(element, list):
# # #             if in_somewhere(element, value):  # Recursive call
# # #                 return True
# # #         elif element == value:
# # #             return True
# # #     return False
# # #
# # #
# # # print(in_somewhere( [[1,2], [3, [[[4], 5]], 6], 7, 8],4))
# # #
# # #
# # #
# # # def binary_search(lst, val):
# # #     low = 0
# # #     high = len(lst) - 1
# # #
# # #     def binary_helper(lst, val, low, high):
# # #         if low > high:
# # #             return False
# # #         else:
# # #             half = (low + high) // 2
# # #             if lst[half] == val:
# # #                 return True
# # #             elif lst[half] < val:
# # #                 return binary_helper(lst, val, half + 1, high)
# # #             else:
# # #                 return binary_helper(lst, val, low, half - 1)
# # #
# # #     return binary_helper(lst, val, low, high)
# # #
# # #
# # # print(binary_search([1,2,3,5,6,7,8],5))
# #
# # def reverse_digits(num):
# #     num_of_digits = 1
# #     remainder = num // 10
# #     while remainder != 0:
# #         remainder //= 10
# #         num_of_digits += 1
# #     total = 0
# #     remainder = num
# #     for i in range(num_of_digits - 1, -1, -1):
# #         total = total + (remainder % 10) * 10 ** i
# #         remainder = remainder // 10
# #
# #     return total
# #
# # print(reverse_digits(1024))
#
# def insertion_sort(lst):
#     for i in range(1,len(lst)):
#         tracker = i
#         while lst[tracker] < lst[tracker - 1] and tracker > 0:
#             lst[tracker], lst[tracker - 1] = lst[tracker - 1], lst[tracker]
#             tracker -= 1
#
#     return lst
#
#
# print(insertion_sort([12,19,17,33,47,1,6,12]))


def selection_sort(lst):
    current_min = 0
    for i in range(1,len(lst)):
        j = i
        while j <= len(lst) - 1:
            if lst[j] < lst[current_min]:
                new_min = j
            j += 1
        cur