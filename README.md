# Python Calculator CLI

A robust command-line calculator written in Python, designed for fast arithmetic, safe input handling, and a clear user experience.

> **Repository:** `DevMuhammadHussnain/Python-Calculator-CLI`

---

## Table of Contents

- [Overview](#overview)
- [Project Goals](#project-goals)
- [Features](#features)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
  - [Interactive Mode](#interactive-mode)
  - [One-Line Expression Mode](#one-line-expression-mode)
  - [Examples](#examples)
- [Supported Operations](#supported-operations)
- [Input Rules & Validation](#input-rules--validation)
- [Warnings & Safety Notes](#warnings--safety-notes)
- [Possible Errors & Troubleshooting](#possible-errors--troubleshooting)
- [Edge Cases](#edge-cases)
- [Testing Guide](#testing-guide)
- [Performance Notes](#performance-notes)
- [Limitations](#limitations)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [License](#license)
- [Author](#author)

---

## Overview

**Python Calculator CLI** is a terminal-based calculator project that focuses on:

- Simplicity for end users
- Readable, maintainable Python code
- Better error messages for invalid input
- Reliable behavior for common arithmetic workflows

This project is ideal for beginners learning Python input/output, conditionals, loops, functions, and exception handling.

---

## Project Goals

1. Provide a lightweight command-line calculator.
2. Minimize crashes from user input mistakes.
3. Offer clear and actionable error feedback.
4. Keep the codebase beginner-friendly and extensible.

---

## Features

- Basic arithmetic operations:
  - Addition
  - Subtraction
  - Multiplication
  - Division
- Optional extended operations (if implemented in code):
  - Power/exponentiation
  - Modulus
  - Floor division
  - Percentage
- Interactive loop for multiple calculations
- Exit command support
- Input validation with defensive error handling
- Human-readable result formatting

---

## Project Structure

> The exact structure may vary depending on your latest commits.

```text
Python-Calculator-CLI/
├─ calculator.py / main.py / app.py   # Core calculator script
├─ README.md                           # Project documentation
└─ (optional) tests/                  # Unit tests (if added)
```

If your main file has a different name, update command examples in this README accordingly.

---

## Requirements

- Python **3.8+** recommended
- Works on:
  - Windows (PowerShell / CMD)
  - Linux
  - macOS

No third-party libraries are required for basic functionality.

---

## Installation

### 1) Clone the repository

```bash
git clone https://github.com/DevMuhammadHussnain/Python-Calculator-CLI.git
cd Python-Calculator-CLI
```

### 2) Run the calculator

```bash
python calculator.py
```

If your entry file is different, replace `calculator.py` with `main.py` or your actual filename.

---

## Usage

### Interactive Mode

Typical flow:

1. Start the program.
2. Enter numbers and operation choice.
3. View result.
4. Continue or exit.

### One-Line Expression Mode

If implemented, you may enter an expression directly (e.g., `2 + 2`).

### Examples

```text
Enter first number: 10
Enter operation (+, -, *, /): /
Enter second number: 2
Result: 5.0
```

```text
Enter first number: 8
Enter operation (+, -, *, /): /
Enter second number: 0
Error: Division by zero is not allowed.
```

---

## Supported Operations

| Operation | Symbol | Example | Result |
|----------|--------|---------|--------|
| Addition | `+` | `2 + 3` | `5` |
| Subtraction | `-` | `7 - 4` | `3` |
| Multiplication | `*` | `6 * 5` | `30` |
| Division | `/` | `9 / 3` | `3.0` |
| Modulus* | `%` | `10 % 3` | `1` |
| Power* | `**` or `^` | `2 ** 3` | `8` |

> `*` Only if implemented in your current code.

---

## Input Rules & Validation

To keep the calculator reliable, apply these rules:

- Accept integers and floats (e.g., `5`, `-3`, `4.25`).
- Reject empty inputs.
- Reject non-numeric input for number fields (`abc`, `4a`, etc.).
- Validate operation symbols before calculation.
- Handle whitespace safely (`"  5  "` should parse as `5` when possible).

Recommended parsing approach:

- Use `try/except` around `float()` conversion.
- Normalize operation input via `.strip()`.

---

## Warnings & Safety Notes

### 1) Division by Zero

- Never allow dividing by zero.
- Show clear message and continue safely.

### 2) Invalid Numeric Input

- Users can enter unexpected values.
- Always validate before computing.

### 3) Unsupported Operations

- If user enters unknown operator, show supported options.

### 4) Floating-Point Precision

- Python float can produce values like `0.30000000000000004`.
- This is normal binary floating-point behavior.
- Optionally format results (e.g., `round(result, 10)`).

### 5) Very Large Numbers

- Extremely large input may be slow or produce `inf` in float contexts.
- Consider adding upper bounds if needed.

### 6) Keyboard Interrupt / Forced Exit

- `Ctrl + C` can interrupt execution.
- Handle `KeyboardInterrupt` gracefully to avoid ugly tracebacks.

### 7) Security Warning (If Using `eval`)

If your code uses `eval()` for expression parsing:

- **Do not** pass raw user input directly to `eval`.
- This can execute arbitrary code and is unsafe.
- Prefer manual parsing or a safe expression parser.

---

## Possible Errors & Troubleshooting

### Error: `ValueError: could not convert string to float`

**Cause:** Non-numeric value entered where number is expected.

**Fix:**
- Ensure input is numeric.
- Add/verify `try/except ValueError` in parsing logic.

### Error: `ZeroDivisionError`

**Cause:** Dividing by zero.

**Fix:**
- Check denominator before division.
- Return user-friendly warning instead of crashing.

### Error: `File not found` when running script

**Cause:** Wrong filename or not in project directory.

**Fix:**
- Confirm script name and location.
- Run from repository root:
  ```bash
  cd Python-Calculator-CLI
  python calculator.py
  ```

### Program exits unexpectedly

**Cause:** Unhandled exception or keyboard interrupt.

**Fix:**
- Add top-level exception handling for predictable exits.
- Log or print clean error messages.

### Operation not recognized

**Cause:** Unsupported operator input.

**Fix:**
- Display valid operators each time input is requested.

---

## Edge Cases

- `0 / n` should return `0.0` when `n != 0`
- Negative values: `-5 + -3`
- Decimal arithmetic: `1.2 * 3.4`
- Repeated operations in loop without memory leaks
- Inputs with spaces: `"   42   "`
- Quick exit keywords: `q`, `quit`, `exit` (if implemented)

---

## Testing Guide

You can test manually with this checklist:

- [ ] Add two positive integers
- [ ] Subtract resulting in negative number
- [ ] Multiply decimals
- [ ] Divide valid values
- [ ] Attempt division by zero
- [ ] Enter invalid first number
- [ ] Enter invalid second number
- [ ] Enter invalid operator
- [ ] Perform multiple operations in one session
- [ ] Exit command works cleanly

### Optional unit test ideas

- Test each operation function independently.
- Test exception handling for bad input.
- Test operation dispatcher with supported/unsupported operators.

---

## Performance Notes

- This CLI is lightweight and fast for normal input sizes.
- Complexity is effectively O(1) per calculation.
- Biggest reliability factor is input validation, not compute speed.

---

## Limitations

- No GUI (command-line only)
- No calculation history (unless added)
- No scientific functions by default (sin/cos/log)
- Float precision limitations inherited from Python numeric model

---

## Roadmap

Potential upgrades:

- [ ] Add scientific calculator mode
- [ ] Add expression parser without `eval`
- [ ] Add calculation history
- [ ] Add memory operations (`M+`, `M-`, `MR`, `MC`)
- [ ] Add unit tests with `pytest`
- [ ] Add CI workflow (GitHub Actions)
- [ ] Package as installable CLI (`pip`)

---

## Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Open a pull request

Please keep code simple, tested, and well-documented.

---

## License

No license file detected by default.

If you want open-source reuse, add a `LICENSE` file (e.g., MIT).

---

## Author

**Muhammad Hussnain**

GitHub: [@DevMuhammadHussnain](https://github.com/DevMuhammadHussnain)

---

If this project helped you, consider giving it a ⭐ on GitHub.
