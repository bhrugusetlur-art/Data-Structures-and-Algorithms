from ArrayStack import ArrayStack

class MaxStack:
    def __init__(self):
        self.maxS = ArrayStack()
        self.curr_max = None

    def __len__(self):
        return len(self.maxS)

    def is_empty(self):
        return len(self) == 0

    def push(self, item):
        if self.is_empty():
            self.curr_max = item
        elif item > self.curr_max:
            self.maxS.push((item, self.curr_max))
            self.curr_max = item
            return
        self.maxS.push((item, None))

    def top(self):
        if self.is_empty():
            raise Exception("Stack is Empty")
        return self.maxS.top()[0]

    def pop(self):
        if self.is_empty():
            raise Exception("Stack is Empty")
        value, previous_max = self.maxS.pop()
        if previous_max is not None:
            self.curr_max = previous_max
        elif len(self.maxS) == 0:
            self.curr_max = None
        return value

    def max(self):
        if self.is_empty():
            raise Exception("Stack is Empty")
        return self.curr_max

# maxS = MaxStack()
# maxS.is_empty()	# line 1
# maxS.top()	# line 2
# maxS.max()	# line 3
# maxS.pop()	# line 4
# maxS.push(4)	# line 5
# maxS.push(1)	# line 6
# maxS.push(6)	# line 7
# maxS.is_empty()	# line 8
# len(maxS)	# line 9
# maxS.max()	# line 10
# maxS.pop()	# line 11
# maxS.max()	# line 12
# maxS.pop()	# line 13
# maxS.top()	# line 14