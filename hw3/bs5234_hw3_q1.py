from ArrayStack import ArrayStack

def evaluate_expression(expression_lst, dict):
    operations = ['+', '-', '*', '/']

    stack = ArrayStack()
    for i in expression_lst:
        if i.isalpha():
            i = dict[i]
        stack.push(i)
        if i in operations:
            stack.pop()
            var1 = stack.pop()
            var2 = stack.pop()
            if i == '+':
                stack.push(float(var2) + float(var1))
            elif i == '-':
                stack.push(float(var2) - float(var1))
            elif i == '*':
                stack.push(float(var2) * float(var1))
            else:
                if var1 == '0':
                    raise ZeroDivisionError('Cannot divide by 0')
                else:
                    stack.push(float(var2) / float(var1))

    return stack.pop()

dict = {}
user_input = input('--> ')
while user_input != 'done()':
    lst = user_input.split()
    if len(lst) == 1 and lst[0].isalpha():
        print(dict[lst[0]])

    elif lst[0].isalpha() and len(lst) > 1 and lst[1] == '=':
        var = lst[0]
        dict[var] = evaluate_expression(lst[2:], dict)
        print(var)

    else:
        print(evaluate_expression(lst, dict))

    user_input = input('--> ')

