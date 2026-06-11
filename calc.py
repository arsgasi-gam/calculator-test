class Calculator:
    def __init__(self):
        self.operators = "+-*/"

    def execute(self, expression: str):
        data = self.input(expression)
        if data[1] == "+":
            return data[0] + data[2]
        if data[1] == "*":
            return data[0] * data[2]
        if data[1] == "-":
            return data[0] - data[2]
        if data[1] == "/":
            return data[0] / data[2]

    def input(self, expression: str):
        data = expression.split()
        if len(data) != 3:
            raise ValueError("not right amount of data")
        num1 = data[0]
        if num1.startswith("-"):
            num1 = data[0][1:]
        num2 = data[2]
        if num2.startswith("-"):
            num2 = data[2][1:]
        if not num1.isdigit() or not num2.isdigit():
            raise TypeError("string not number")
        if data[1] not in self.operators:
            raise ValueError("no operator")
        if data[2] == "0":
            raise ZeroDivisionError("division by 0")
        return [int(data[0]), data[1], int(data[2])]
