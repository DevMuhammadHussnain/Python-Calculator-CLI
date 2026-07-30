from .Restrict import VerifyReg

reg = VerifyReg()

class Cacl:
    def __init__(self):
        self.allowed_functions = reg.Allow_

    def cacl(self, expression):
        # Evaluate the expression using only allowed functions
        return eval(expression, {"__builtins__": None}, self.allowed_functions)
    