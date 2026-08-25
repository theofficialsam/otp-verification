# OTP Verification 🔐

A simple Python program that generates a random 4-digit OTP and asks the user to enter it for verification.

The program demonstrates basic concepts such as random number generation, functions, loops, input validation, and conditional statements.

## Features

* Generates a random 4-digit OTP
* Accepts user input
* Validates the entered OTP
* Handles invalid input
* Displays access granted or denied messages
* Continues asking until the correct OTP is entered

## How It Works

The program generates an OTP using Python's built-in `random` module:

```python
random.randint(1000, 9999)
```

The user is then asked to enter the generated OTP.

If the entered value matches the generated OTP:

```text
Access granted 🔓
```

Otherwise:

```text
Access denied 🔒
```

The program continues until the correct OTP is entered.

## Example

```text
Your 4-digit OTP is: 🔑 5832

Please enter the 4-digit OTP generated above: 🔐 1234
Access denied! 🔒

Please enter the 4-digit OTP generated above: 🔐 5832
Access granted! 🔓
```

## Concepts Practiced

* Python functions
* Random number generation
* `random.randint()`
* `while` loops
* `if/else` statements
* User input
* Exception handling
* `try/except`
* Boolean conditions

## Requirements

* Python 3.x
* No external libraries

The `random` module is included with Python.

## Running the Program

Run the program with:

```bash
python Main.py
```

## Important Note

This project is intended for learning Python programming.

The OTP is printed directly to the screen for demonstration purposes. A real authentication system should not display the verification code to the person attempting to authenticate, and should use additional security controls.

## Purpose

This project was created as a Python practice project to understand random number generation, input validation, loops, and basic authorization logic.
