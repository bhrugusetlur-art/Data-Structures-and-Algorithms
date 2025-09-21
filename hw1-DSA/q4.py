def fibs(n):
    yield 1
    first = 0
    second = 1
    for i in range(n-1):
        num = first + second
        yield num
        first, second = second, num


