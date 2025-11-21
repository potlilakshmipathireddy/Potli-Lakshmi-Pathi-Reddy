class Calculator:
    def calculate(self, a, b, c):
        if c == "add":
            return a + b
        elif c == "sub":
            return a - b
        elif c== "mul":
            return a * b
        elif c == "div":
            return a / b

a = float(input())
b = float(input())
c = input()

calc = Calculator()
print(calc.calculate(a, b, c))

