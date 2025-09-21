class Complex:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def __add__(self, other):
        new_a = self.a + other.a
        new_b = self.b + other.b
        return f'{new_a}+{new_b}i'

    def __sub__(self, other):
        new_a = self.a - other.a
        new_b = self.b - other.b
        return f'{new_a}+{new_b}i'

    def __mul__(self, other):
        new_a = (self.a * other.a) - (self.b * other.b)
        new_b = (self.a * other.b) + (self.b * other.a)
        return f'{new_a}+{new_b}i'

    def __iadd__(self, other):
        self.a += other.a
        self.b += other.b
        return self

    def __repr__(self):
        sign = '+' if self.b >= 0 else '-'
        return f'{self.a}{sign}{self.b}i'


cmplx1 = Complex(5,2)
cmplx2 = Complex(3,3)

print(cmplx1 * cmplx2)

print(cmplx1)
print(cmplx2)