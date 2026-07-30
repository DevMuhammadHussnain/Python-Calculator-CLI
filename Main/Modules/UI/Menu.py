from rich.text import Text
from rich.panel import Panel
from rich.align import Align
from rich import box


class ShowMenu:
    def __init__(self, console):
        self.console = console

    def help_menu(self):
        """Display the help menu."""
        self.console.clear()

        title = Text("⚡ HELP MENU ⚡", style="bold bright_cyan")

        body = Text(style="white")
        body.append("Available Commands:\n\n", style="bold bright_green")

        commands = [
    "[bold green]help[/]: Show this help menu",
    "[bold green]clear[/]: Clear the console",
    "[bold green]exit[/]: Exit the calculator",
     "[bold green]is_allowed[/]: Show if function is available or not",

    "",
    "[bold yellow]Basic Operators[/]",
    "+ : Addition",
    "- : Subtraction",
    "*: Multiplication",
    "/ : Division",
    "% : Modulus",
    "** : Power (Exponentiation)",

    "",
    "[bold yellow]Grouping[/]",
    "( ) : Parentheses",

    "",
    "[bold yellow]Trigonometric Functions[/]",
    "sin(x)",
    "cos(x)",
    "tan(x)",
    "asin(x)",
    "acos(x)",
    "atan(x)",
    "sind(x) : Sine (Degrees)",
    "cosd(x) : Cosine (Degrees)",
    "tand(x) : Tangent (Degrees)",

    "",
    "[bold yellow]Hyperbolic Functions[/]",
    "sinh(x)",
    "cosh(x)",
    "tanh(x)",
    "asinh(x)",
    "acosh(x)",
    "atanh(x)",

    "",
    "[bold yellow]Logarithms[/]",
    "log(x)",
    "log10(x)",
    "log2(x)",

    "",
    "[bold yellow]Powers & Roots[/]",
    "pow(x, y)",
    "sqrt(x)",
    "cbrt(x)",
    "proot(x, n)",

    "",
    "[bold yellow]Rounding[/]",
    "round(x)",
    "ceil(x)",
    "floor(x)",
    "trunc(x)",

    "",
    "[bold yellow]Combinatorics[/]",
    "fact(n)",
    "perm(n, r)",
    "comb(n, r)",

    "",
    "[bold yellow]Number Functions[/]",
    "abs(x)",
    "fabs(x)",
    "gcd(a, b)",
    "lcm(a, b)",
    "mod(a, b)",
    "remainder(a, b)",
    "fmod(a, b)",

    "",
    "[bold yellow]Geometry[/]",
    "hypot(x, y)",
    "dist(x1, y1, x2, y2)",

    "",
    "[bold yellow]Conversions[/]",
    "degrees(x)",
    "radians(x)",

    "",
    "[bold yellow]Statistics[/]",
    "max(a, b, ...)",
    "min(a, b, ...)",
    "sum(a, b, ...)",

    "",
    "[bold yellow]Random[/]",
    "rand()",
    "randint(a, b)",
    "uniform(a, b)",

    "",
    "[bold yellow]Constants[/]",
    "pi",
    "PI",
    "e",
    "tau",
    "inf",
    "nan",

    "",
    "[bold yellow]Examples[/]",
    "2 + 5 * 10",
    "(2 + 5) * 10",
    "sqrt(25)",
    "sin(pi / 2)",
    "pow(2, 10)",
    "fact(5)",
    "log10(1000)",
    "gcd(48, 18)",
    "randint(1, 100)",
]

        body = Text(style="white")
        body = Text.from_markup(
    "[bold bright_green]Available Commands:[/]\n\n"
    + "\n".join(commands)
)

        panel = Panel(
            Align.left(body),
            title=title,
            title_align="left",
            subtitle="[bold green]End of Help[/]",
            subtitle_align="center",
            border_style="bright_cyan",
            box=box.DOUBLE_EDGE,
            padding=(1, 2),
            expand=True,
        )

        self.console.print()
        self.console.print(panel)
        self.console.print()


