import numpy as np

def finite_difference_derivative(coefficients: list, x: float, h: float) -> tuple[float, float, float]:
    """
    Returns the value at x, the value at x plus h, and the estimated slope.
    """
    def polynomial(x):
        result = 0.0

        for c in reversed(coefficients):
            result = result * x + c

        return result

    fx = polynomial(x)
    fxh = polynomial(x + h)

    slope = (fxh - fx)/h

    return float(fx), float(fxh), float(slope)
