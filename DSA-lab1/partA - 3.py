'''
def powers_of_two(n):
    for i in range(n):
        yield 2 ** i

for power in powers_of_two(6):
    print(power)
'''

def fibs(n):
    yield 1
    first = 0
    second = 1
    for i in range(n-1):
        num = first + second
        yield num
        first, second = second, num


for i in fibs(8):
    print(i)