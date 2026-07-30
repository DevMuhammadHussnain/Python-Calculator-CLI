import math
import random


class VerifyReg:
    def __init__(self):
        self.Allow_ = {
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,

    "asin": math.asin,
    "acos": math.acos,
    "atan": math.atan,

    "sind": lambda x: math.sin(math.radians(x)),
    "cosd": lambda x: math.cos(math.radians(x)),
    "tand": lambda x: math.tan(math.radians(x)),

    "sinh": math.sinh,
    "cosh": math.cosh,
    "tanh": math.tanh,

    "asinh": math.asinh,
    "acosh": math.acosh,
    "atanh": math.atanh,

    "sec": lambda x: 1 / math.cos(x),
    "csc": lambda x: 1 / math.sin(x),
    "cot": lambda x: 1 / math.tan(x),

    "sech": lambda x: 1 / math.cosh(x),
    "csch": lambda x: 1 / math.sinh(x),
    "coth": lambda x: 1 / math.tanh(x),

    "log": math.log,
    "log10": math.log10,
    "log2": math.log2,
    "ln": math.log,

    "exp": math.exp,
    "pow": lambda a, b: math.pow(a, b),

    "sqrt": math.sqrt,
    "cbrt": lambda x: x ** (1 / 3),
    "proot": lambda x, n: x ** (1 / n),

    "ceil": math.ceil,
    "floor": math.floor,
    "round": round,
    "trunc": math.trunc,

    "fact": math.factorial,
    "factorial": math.factorial,
    "perm": math.perm,
    "comb": math.comb,

    "gcd": math.gcd,
    "lcm": math.lcm,

    "abs": abs,
    "fabs": math.fabs,
    "copysign": math.copysign,

    "degrees": math.degrees,
    "radians": math.radians,

    "hypot": math.hypot,
    "dist": lambda x1, y1, x2, y2: math.dist((x1, y1), (x2, y2)),

    "prod": lambda *args: math.prod(args),
    "sum": lambda *args: sum(args),
    "max": max,
    "min": min,

    "fsum": lambda *args: math.fsum(args),

    "remainder": math.remainder,
    "fmod": math.fmod,
    "mod": lambda a, b: a % b,

    "isfinite": math.isfinite,
    "isinf": math.isinf,
    "isnan": math.isnan,
    "isclose": math.isclose,

    "gamma": math.gamma,
    "lgamma": math.lgamma,
    "erf": math.erf,
    "erfc": math.erfc,

    "pi": math.pi,
    "PI": math.pi,
    "e": math.e,
    "tau": math.tau,
    "inf": math.inf,
    "nan": math.nan,

    "rand": random.random,
    "randint": lambda a, b: random.randint(int(a), int(b)),
    "uniform": random.uniform,

    "bin": lambda n: format(int(n), "b"),
    "oct": lambda n: format(int(n), "o"),
    "hex": lambda n: format(int(n), "X"),

    "int": int,
    "float": float,

    "is_allowed": self.is_allowed,
}

    def is_allowed(self, func):
        if func in self.Allow_:
            return "Function is allowed"

        if func in self.Allow_.values():
            return "Function is allowed"

        return "Function is not allowed"
