# Command-Line Calculator

A menu-driven calculator built with Python. Choose an operation, enter two numbers, and get the result instantly.

## How it works

1. A menu lists the available operations:
   - **1.** Addition
   - **2.** Subtraction
   - **3.** Multiply
   - **4.** Division
   - **5.** Exit
2. Enter the operation number.
3. Enter two numbers (whole numbers or decimals).
4. The result is printed, then the menu appears again so you can do another calculation.
5. Choose **5** to exit.

## Features

- Supports whole numbers, decimals, and negative numbers
- Clean output: `5 + 3 = 8` instead of `5.0 + 3.0 = 8.0`
- Input validation:
  - Non-numeric input is rejected and asked again
  - Invalid menu choices show a message and return to the menu
- Division by zero is handled with a friendly message instead of a crash
- Each operation is its own function, with the math kept separate from input and display
- Runs in a loop until the user chooses to exit

## Sample session

```
----------MENU------------

 1.Addition
 2.Subtraction
 3.Multiply
 4.Division
 5.exit
Enter the operation number:1
Enter 1st number:5
Enter 2nd number:3
Result: 5 + 3 = 8
----------MENU------------

 1.Addition
 2.Subtraction
 3.Multiply
 4.Division
 5.exit
Enter the operation number:4
Enter 1st number:10
Enter 2nd number:0
cannot be divided by zero
```

## How to run

Requires Python 3.10 or newer (the code uses `match` / `case`).

```
python calculator.py
```

(Replace `calculator.py` with the name of your file.)

## What I learned

- Writing small, single-purpose functions
- Input validation with `try` / `except ValueError`
- Raising and catching exceptions (`ZeroDivisionError`)
- Keeping calculation logic separate from input and printing
- Using a `main()` function with the `if __name__ == "__main__":` guard
- Debugging real problems: crashes after renaming functions, missing `return` values, and mismatched exception types
