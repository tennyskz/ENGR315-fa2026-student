"""ENGR 315 | Nonlinear Systems Assignment

Complete the four functions below. Do not change their names, parameters,
or return types. Submit this file to Gradescope.

You may use NumPy and SciPy. Do not hard-code the final dimensions.
"""
import numpy as np
from scipy.optimize import root


def residuals(dimensions):
    """Return a NumPy array of shape (2,) with [f1, f2].

    f1(x, y) = x**2 + y**2 - 41
    f2(x, y) = x + y - 9
    """
    # TODO (20 points): implement the nonlinear equations.

    x,y = dimensions
    f1 = x ** 2 + y ** 2 - 41
    f2 = x + y - 9

    return np.array([f1, f2], dtype=float)


def jacobian(dimensions):
    """Return a NumPy array of shape (2, 2) containing the Jacobian."""
    # TODO (20 points): implement the Jacobian matrix.
    x,y = dimensions

    j1 = x*2
    j2 = y*2

    return np.array([[j1, j2], [1, 1]], dtype=float)


def newton_raphson(initial_guess, tolerance=1e-6, max_iterations=50):
    """Return a NumPy array of shape (2,) with the converged dimensions.

    Use a for loop and np.linalg.solve(J, -F). Stop when the maximum
    absolute residual is strictly smaller than tolerance. If the solver
    does not converge within max_iterations, raise RuntimeError.
    """
    # TODO (40 points): implement the iterative Newton-Raphson algorithm.

    dimensions = np.array(initial_guess, dtype=float)

    for iteration in range(max_iterations+1):
        
        F = residuals(dimensions)
        J = jacobian(dimensions)
        error = np.max(np.abs(F))

        if error < tolerance:
            return dimensions

        if iteration == max_iterations:
            raise RuntimeError("Max iterations reached without convergence.")

        correction = np.linalg.solve(J, -F)
        dimensions += correction


    return dimensions


def solve_scipy(initial_guess):
    """Return a NumPy array of shape (2,) using scipy.optimize.root.

    Check solution.success. Raise RuntimeError if the solver fails.
    """
    # TODO (20 points): use root() to solve the system.
    
    hybrid = root(residuals, initial_guess, method="hybr")

    if not hybrid.success:
        raise RuntimeError("SciPy root solver failed to converge.")

    return hybrid.x

if __name__ == "__main__":
    guess = np.array([3.0, 6.0])
    print("Initial guess:", guess)
    print("Residuals at guess:", residuals(guess))
    print("Jacobian at guess:\n", jacobian(guess))
    print("NumPy Newton-Raphson:", newton_raphson(guess))
    print("SciPy root:", solve_scipy(guess))
