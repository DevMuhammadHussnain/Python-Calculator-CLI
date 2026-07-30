from rich.console import Console
from Modules import *
import sys
console = Console()
Res = Cacl()
ui = Control()
Menu = ShowMenu(console)
ui.load(2)
ui.showUi()

while True:
    try:
        command = console.input(Control.prompt()).strip()

        if not command:
            continue

        if command.lower() == "help":
            Menu.help_menu()

        elif command.lower() == "clear":
            console.clear()

        elif command.lower() == "exit":
            console.print(
                "Exiting the calculator. Goodbye!",
                style="bold yellow"
            )
            console.input("[dim]Press Enter to exit...[/]")
            break

        else:
            result = Res.cacl(command)
            ui.showResult_BOX(command, str(result))


    except NameError:
        console.print("[bold red]Unknown command or function.[/] Type [cyan]help[/] to see available      commands.")

    except SyntaxError:
        console.print("[bold red]Invalid expression.[/] Check your syntax.")

    except ZeroDivisionError:
        console.print("[bold red]Cannot divide by zero.")

    except ValueError as e:
        console.print(f"[bold red]{e}")

    except TypeError:
        console.print("[bold red]Invalid arguments for function.")

    except Exception:
        console.print("[bold red]Invalid input.[/] Type [cyan]help[/] for examples.")
    except KeyboardInterrupt:
        console.print("\n[bold yellow]Exiting the calculator. Goodbye![/]")
        console.input("[dim]Press Enter to exit...[/]")
        sys.exit(0)
    except EOFError:
        console.print("\n[bold yellow]Exiting the calculator. Goodbye![/]")
        console.input("[dim]Press Enter to exit...[/]")
        sys.exit(0)
    except Exception as e:
        console.print(f"[bold red]An unexpected error occurred: {e}")