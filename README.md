# Quadratic Equation Solver

A simple Python script that solves quadratic equations using the discriminant.

## How it works
- Reads coefficients `a`, `b`, `c` from user input
- Checks that `a` is not zero
- Computes the discriminant: `D = b ** 2 − 4ac`
- Prints 2 roots if `D > 0`, 1 root if `D == 0`, no roots if `D < 0`

## How to run
```
python discriminant.py
```

## Example
Input: `4`, `6`, `2` → Output: `2 roots -0.5 -1.0`
