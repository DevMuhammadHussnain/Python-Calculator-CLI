import time

from rich import box
from rich.align import Align
from rich.console import Console
from rich.live import Live
from rich.panel import Panel
from rich.spinner import Spinner
from rich.text import Text

class Control:
    def __init__(
        self,
        spinner_name="Loading...",
        spinner_type="dots",
        spinner_color="green",
    ):
        self.console = Console()
        self.spinner = Spinner(
            spinner_type,
            text=spinner_name,
            style=spinner_color,
        )

    def load(self, seconds=3):
        """Show loading spinner."""
        with Live(
            self.spinner,
            refresh_per_second=12,
            transient=True,
        ):
            time.sleep(seconds)

        self.console.clear()

    def showUi(self):
        """Display the calculator home screen."""
        self.console.clear()

        title = Text(
            "⚡ ADVANCED CALCULATOR ⚡",
            style="bold bright_cyan",
        )

        body = Text(justify="center")
        body.append(
            "🚀 Welcome!\n\n",
            style="bold bright_green",
        )
        body.append(
            "A modern calculator built with Python.\n\n",
            style="white",
        )
        body.append(
            "Type 'help' for a list of commands.\n",
            style="bright_black",
        )
        panel = Panel(
            Align.center(body),
            title=title,
            title_align="center",
            subtitle="[bold bright_black]Version 1.0[/]",
            subtitle_align="center",
            border_style="bright_blue",
            box=box.DOUBLE,
            padding=(1, 4),
            expand=True,
        )

        self.console.print(panel)

    @staticmethod
    def prompt(text=">>> "):
        """Return a styled Rich prompt."""
        return f"[bold bright_green]{text}[/]"

    def showResult_BOX(self, inp, result):
        """Display the result in a styled box."""

        body = Text(justify="left")
        body.append(f"{result}", style="bold bright_white")

        panel = Panel(
            Align.left(body),
            title=f"[bold bright_cyan]⚡ {inp}[/]",
            title_align="left",
            subtitle="[bold green]Completed ✔[/]",
            subtitle_align="center",
            border_style="bright_cyan",
            box=box.DOUBLE_EDGE,
            expand=True,
            padding=(1, 1),
        )
        self.console.print("\n")
        self.console.print(panel)
        self.console.print("\n")