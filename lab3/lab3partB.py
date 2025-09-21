 from queue import ArrayQueue
# #
# # class MeanQueue:
# #     def __init__(self):
# #         self.data = ArrayQueue()
# #         self.total = 0
# #     def __len__(self):
# #         return len(self.data)
# #
# #     def is_empty(self):
# #         return len(self) == 0
# #
# #     def enqueue(self, e):
# #         self.data.enqueue(e)
# #         if isinstance(e, int) or isinstance(e, float):
# #             self.total += e
# #
# #     def dequeue(self):
# #         val = self.data.dequeue()
# #         self.total -= val
# #         return val
# #
# #     def first(self):
# #         return self.data.first()
# #
# #     def sum(self):
# #         return self.total()
# #
# #     def mean(self):
# #         return (self.total / len(self))
# #
# #
# # def remove_all(queue, element):
# #     counter = 0
# #     for i in range(len(queue)):
# #         val = queue.dequeue()
# #         if val != element:
# #             queue.enqueue(val)
# #         else:
# #             counter += 1
# #     return counter
# #
# # def main():
# #     s = MeanQueue()
# #     s.enqueue(1)
# #     s.enqueue(2)
# #     s.enqueue(3)
# #     s.enqueue(4)
# #     s.enqueue(5)
# #
# #     print(remove_all(s, 2))
# #
# # main()
#
# from queue import ArrayQueue
#
# class Stack_push:
#     def __init__(self):
#         self.stack = ArrayQueue()
#
#     def __len__(self):
#         return len(self.stack)
#
#     def is_empty(self):
#         return len(self.stack) == 0
#
#     def enqueue(self, e):
#         self.stack.enqueue(e)
#
#     def dequeue(self):
#         if self.stack.is_empty():
#             print('Stack is empty')
#         else:
#             val = self.stack.dequeue()
#             return val
#
#
#
#

class Stack_Pop:
    def __init__(self):
        self.stack = ArrayQueue()

    def enqueue(self, e):
        self.stack.data_arr[0] = e

    def dequeue(self):
        value = self.stack.data_arr[-1] = None
