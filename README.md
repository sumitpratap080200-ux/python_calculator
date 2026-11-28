

# Interactive Calculator & Unit Converter

**Project:** InternCircle Project 01 – Python Programming  
**Language:** Python 3.10 or newer  
**Type:** Command-line (CLI) application

## Overview

Interactive Calculator & Unit Converter is a beginner-friendly Python command-line program. It performs basic arithmetic, converts common units, and provides a simple currency converter. The menu keeps running until the user chooses to quit.

## Features

### Arithmetic operations
- Addition
- Subtraction
- Multiplication
- Division, with protection against division by zero

### Unit conversions
- Kilometres to miles
- Celsius to Fahrenheit
- Kilograms to pounds

### Currency conversion
- Supports INR, USD, EUR, and GBP.
- Uses sample fixed exchange rates stored in the source code.
- **Note:** These are not live exchange rates. Update `CURRENCY_RATES` in `calculator.py` before relying on currency results.

### Input validation
- Re-prompts when a number or menu choice is invalid.
- Handles text and empty numeric input without crashing.
- Rejects non-finite numeric values such as `nan` and `inf`.
- Uses `while` loops and `try-except` for safe input handling.

## Requirements

- Python 3.10 or newer
- No third-party packages are required

## Project files

```text
calculator-project/
├── calculator.py
└── README.md
```

## How to run

1. Download or extract the project files.
2. Open a terminal in the project folder.
3. Run:

```bash
python calculator.py
```

On some systems, use:

```bash
python3 calculator.py
```

The program displays a menu. Enter the number for the operation you want, follow the prompts, and choose **6. Quit** to exit.

## Main menu

```text
========== INTERACTIVE CALCULATOR ==========
1. Add
2. Subtract
3. Multiply
4. Divide
5. Convert Units / Currency
6. Quit
```

## Example

```text
Choose an option (1-6): 1
Enter the first number: 10
Enter the second number: 5
Result: 15.0
```

## Conversion formulas

- Kilometres to miles: `miles = kilometres * 0.621371`
- Celsius to Fahrenheit: `fahrenheit = celsius * 9 / 5 + 32`
- Kilograms to pounds: `pounds = kilograms * 2.20462`

## Testing checklist

Try the following cases before submission:

- Add, subtract, multiply, and divide positive numbers.
- Divide by zero and confirm that a friendly message appears.
- Enter letters or leave a numeric input empty.
- Enter a negative number.
- Test each unit conversion.
- Try a supported currency pair and an unsupported currency code.
- Choose an invalid menu option.
- Choose Quit and confirm that the program exits.

## Implementation notes

- Each arithmetic operation and conversion is implemented in a separate function.
- Conversion factors and sample currency rates are kept in dictionaries near the top of the file.
- The application uses a menu loop and does not use `eval()`.

## Currency-rate disclaimer

The currency values in `calculator.py` are approximate sample rates for demonstration. They may be outdated and should not be treated as financial or trading rates. This project does not fetch exchange rates from an online service.

## Author

Add your name, college, course, or other submission details here if required.


