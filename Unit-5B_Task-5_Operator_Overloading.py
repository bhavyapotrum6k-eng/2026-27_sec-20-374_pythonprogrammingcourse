class Number:
    def __init__(self, n):
        self.n = n

    def __add__(self, other):
        return Number(self.n + other.n)

    def __str__(self):
        return str(self.n)

n1 = Number(10)
n2 = Number(20)
n3 = n1 + n2

print("Sum:", n3)
