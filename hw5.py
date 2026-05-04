import math
class Rational:
    def __init__(self, n, d=None):
        if d is None:
            if isinstance(n, str):
                self.n, self.d = map(int, n.split('/'))
            else:
                self.n = n
                self.d = 1
        else:
            self.n = n
            self.d = d
        if self.d == 0:
            raise ZeroDivisionError
        
        self.reduce()

    def reduce(self):
        g = math.gcd(self.n, self.d)
        self.n //= g
        self.d //= g

    def __add__(self, other):
        if isinstance(other, int):
            other = Rational(other)
        return Rational(self.n * other.d + other.n * self.d, self.d*other.d)
    
    def __sub__(self, other):
        if isinstance(other, int):
            other = Rational(other)
        return Rational(self.n * other.d - other.n * self.d, self.d * other.d)
    
    def __mul__(self, other):
        if isinstance(other, int):
            other = Rational(other)
        return Rational(self.n * other.n, self.d * other.d)
    
    def __truediv__(self, other):
        if isinstance(other, int):
            other = Rational(other)
        return Rational(self.n * other.d, self.d * other.n)
    
    def __call__(self):
        return self.n / self.d
    
    def __str__(self):
        return f"{self.n}/{self.d}"
    
def parse(token):
    if '/' in token:
        return Rational(token)
    return Rational(int(token))

def calculate(expr):
    tokens = expr.split()
    i = 0
    while i < len(tokens):
        if tokens[i] in ('*', '/'):
            left = parse(tokens[i-1])
            right = parse(tokens[i+1])

            if tokens[i] == '*':
                res = left * right
            else:
                res = left / right
            tokens[i-1:i+2] = [str(res)]
            i = 0
        else:
            i += 1
    result = parse(tokens[0])
    i = 1
    while i < len(tokens):
        op = tokens[i]
        val = parse(tokens[i+1])
        if op == '+':
            result = result + val
        else:
            result = result - val
        i +=2
    return result


with open("input01.txt") as f:
    lines = f.readlines()
for line in lines:
    expr = line.strip()
    if expr == "":
        continue  
    res = calculate(expr)

    print(expr)
    print(res, res())
    print()