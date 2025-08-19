def double(x):
    return x * 2

def divide(numerator, denominator):
    if denominator == 0:
        raise ZeroDivisionError("Denominator cannot be zero.")
    return numerator / denominator