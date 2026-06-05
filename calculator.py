"""Simple calculator module."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    # BUG: no zero-check, no type validation
    return a / b


def power(a, b):
    # questionable: very slow for huge b
    result = 1
    for _ in range(b):
        result = result * a
    return result
