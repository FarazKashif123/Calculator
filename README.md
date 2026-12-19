# Calculator

A simple command-line calculator written in Python. It handles addition, subtraction, multiplication, division, powers and modulus, and returns an error message when you try to divide by zero.

## Usage

```bash
python basics.py
```

Pick an operation (1-6), then enter two numbers:

```
Select operation:
1. Add
2. Subtract
3. Multiply
4. Divide
5. Power
6. Modulus
Enter choice (1-6): 3
Enter first number: 6
Enter second number: 7
6.0 * 7.0 = 42.0
Do another calculation? (y/n): n
Goodbye!
```

The calculator keeps running until you answer anything other than `y`.

## Using the functions in your own code

```python
from basics import add, subtract, multiply, divide, power, modulus

print(divide(10, 4))  # 2.5
```

## Requirements

Python 3.6 or newer. No extra packages needed.

## Running the tests

```bash
python -m unittest test_basics.py
```
