# Python Calculator CLI

A terminal calculator built in Python with a Rich UI, expression evaluation, and many math functions (trigonometry, logarithms, combinatorics, random, conversions, constants, and more).

> Repository: `DevMuhammadHussnain/Python-Calculator-CLI`

---

## Table of Contents

- [What this project is](#what-this-project-is)
- [Real project structure](#real-project-structure)
- [Tech stack](#tech-stack)
- [How it works](#how-it-works)
- [Requirements](#requirements)
- [Install and run](#install-and-run)
- [Commands](#commands)
- [Expression examples](#expression-examples)
- [Supported functions and constants](#supported-functions-and-constants)
- [Warnings and security notes](#warnings-and-security-notes)
- [Possible errors and why they happen](#possible-errors-and-why-they-happen)
- [Known limitations](#known-limitations)
- [License](#license)

---

## What this project is

This is an **interactive calculator shell**.
You type expressions like:

- `2 + 5 * 10`
- `sqrt(25)`
- `sin(pi / 2)`
- `randint(1, 100)`

and the app evaluates them, then prints the result in a styled output panel.

It is not a basic 2-number calculator prompt. It is an expression-based evaluator.

---

## Real project structure

```text
Python-Calculator-CLI/
├─ Main/
│  ├─ main.py
│  └─ Modules/
│     ├─ __init__.py
│     ├─ Services/
│     │  ├─ Cacl.py
│     │  ├─ Restrict.py
│     │  └─ __init__.py
│     └─ UI/
│        ├─ control.py
│        ├─ Menu.py
│        └─ __init__.py
├─ LICENSE
└─ README.md
```

---

## Tech stack

- **Language:** Python
- **UI library:** [Rich](https://github.com/Textualize/rich)
- **Math backend:** Python `math` module
- **Random backend:** Python `random` module

---

## How it works

1. `Main/main.py` starts the app and initializes:
   - `Cacl()` for expression evaluation
   - `Control()` for splash/result UI
   - `ShowMenu()` for help screen
2. User enters a command or expression in a loop.
3. Special commands:
   - `help` → displays function/operator help panel
   - `clear` → clears terminal
   - `exit` → exits app
4. Other input is evaluated by:
   - `Main/Modules/Services/Cacl.py`
   - using `eval(expression, {"__builtins__": None}, allowed_functions)`
5. Allowed symbols/functions/constants are defined in:
   - `Main/Modules/Services/Restrict.py` (`VerifyReg.Allow_`)

---

## Requirements

- Python **3.8+** (3.10+ recommended for broad math function compatibility)
- `rich` library

Install dependency:

```bash
pip install rich
```

---

## Install and run

```bash
git clone https://github.com/DevMuhammadHussnain/Python-Calculator-CLI.git
cd Python-Calculator-CLI/Main
python main.py
```

> Important: run from the `Main` directory so imports like `from Modules import *` work as expected.

---

## Commands

Inside the running app:

- `help` → show full help menu
- `clear` → clear screen
- `exit` → quit calculator

Any other input is treated as an expression.

---

## Expression examples

```text
2 + 5 * 10
(2 + 5) * 10
sqrt(25)
sin(pi / 2)
pow(2, 10)
fact(5)
log10(1000)
gcd(48, 18)
randint(1, 100)
is_allowed("sqrt")
```

---

## Supported functions and constants

These come directly from `VerifyReg.Allow_` in `Restrict.py`.

### Arithmetic / operators

- `+`, `-`, `*`, `/`, `%`, `**`, parentheses `( )`

### Trigonometric

- `sin`, `cos`, `tan`
- `asin`, `acos`, `atan`
- Degree variants: `sind`, `cosd`, `tand`

### Hyperbolic

- `sinh`, `cosh`, `tanh`
- `asinh`, `acosh`, `atanh`
- `sech`, `csch`, `coth`

### Logarithms and exponentials

- `log`, `log10`, `log2`, `ln`
- `exp`, `pow`

### Roots and rounding

- `sqrt`, `cbrt`, `proot`
- `ceil`, `floor`, `round`, `trunc`

### Combinatorics

- `fact`, `factorial`, `perm`, `comb`

### Number / utility

- `gcd`, `lcm`
- `abs`, `fabs`, `copysign`
- `degrees`, `radians`
- `hypot`, `dist`
- `prod`, `sum`, `max`, `min`, `fsum`
- `remainder`, `fmod`, `mod`
- `isfinite`, `isinf`, `isnan`, `isclose`
- `gamma`, `lgamma`, `erf`, `erfc`

### Random

- `rand`, `randint`, `uniform`

### Conversions

- `bin`, `oct`, `hex`
- `int`, `float`

### Constants

- `pi`, `PI`, `e`, `tau`, `inf`, `nan`

### Utility checker

- `is_allowed(name_or_function)`

---

## Warnings and security notes

### 1) `eval()` is used

The calculator evaluates user input with Python `eval`.
Although builtins are disabled (`"__builtins__": None`) and only allowed names are exposed, `eval` is still sensitive and should be treated carefully.

### 2) Domain/math errors can occur

Some valid-looking expressions can fail mathematically, for example:

- `sqrt(-1)`
- `log(0)`
- `acos(2)`
- `fact(5.5)`

### 3) Division by zero

- `1 / 0`
- `mod(10, 0)`
- `fmod(10, 0)`

will raise division-style errors.

### 4) Python version compatibility

Functions like `math.perm` and `math.comb` require newer Python versions.
Use Python 3.8+ (preferably modern 3.x).

### 5) Import path dependency

Running from repo root with `python Main/main.py` may fail depending on environment/module path handling.
Safest path is:

```bash
cd Main
python main.py
```

---

## Possible errors and why they happen

### `NameError`
Unknown function/symbol used.

Example:

```text
unknown_function(5)
```

### `SyntaxError`
Expression syntax is invalid.

Example:

```text
2 + * 3
```

### `ZeroDivisionError`
Division/modulo by zero.

### `ValueError`
Invalid argument value for a valid function.

Examples:

- `sqrt(-9)`
- `log(-1)`

### `TypeError`
Wrong argument type/count.

Examples:

- `gcd(5)`
- `fact(2.2)`

### `KeyboardInterrupt` / `EOFError`
User interrupted input (`Ctrl+C` / `Ctrl+D` depending terminal).

---

## Known limitations

- No history persistence
- No unit tests in repository currently
- No packaging metadata (`requirements.txt` / `pyproject.toml`) yet
- `eval`-based design (even restricted) may not be ideal for maximum security

---

## License

This project includes an **MIT License** in `LICENSE`.
