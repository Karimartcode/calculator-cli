import math

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return None
    return a / b


def power(a, b):
    return a ** b


def modulo(a, b):
    if b == 0:
        return None
    return a % b


def sqrt(a):
    if a < 0:
        return None
    return math.sqrt(a)


def factorial(n):
    if n < 0:
        return None
    result = 1
    for i in range(1, int(n) + 1):
        result *= i
    return result


def percentage(a, b):
    return (a * b) / 100
