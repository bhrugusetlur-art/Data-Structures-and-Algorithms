from stack_adt import ArrayStack

def prefix_calc(lst):
    stack = ArrayStack()
    for i in lst:
        if isinstance(i, int):
            stack.push(i)
        else:
            var1 = stack.pop()
            var2 = stack.pop()
            if i == '+':
                stack.push(var1 + var2)
            elif i == '-':
                stack.push(var1 - var2)
            elif i == '*':
                stack.push(var1 * var2)
            else:
                stack.push(var1 / var2)
    return stack.pop()

operation = input('--> ')
while operation != 'done()':
