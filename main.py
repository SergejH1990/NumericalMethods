import sympy as sp
from NumericalMethods.BisectionMethod import BisectionMethod
from NumericalMethods.FixedPointMethod import FixedPointMethod


def get_valid_expression(prompt):
    x = sp.Symbol('x')
    while True:
        expr_str = input(prompt).strip()
        try:
            expr = sp.sympify(expr_str)
            # Ensure the expression only uses 'x' (or is a constant)
            if not expr.free_symbols.issubset({x}):
                print(f"Error: Only variable 'x' is allowed (found {expr.free_symbols}).")
                continue
            return expr_str
        except sp.SympifyError:
            print("Invalid math syntax. Examples: x**2 - 4, cos(x) - x, sqrt(x + 2)")


def get_valid_float(prompt, positive_only=False):
    while True:
        try:
            val = float(input(prompt).strip())
            if positive_only and val <= 0:
                print("Value must be greater than 0.")
                continue
            return val
        except ValueError:
            print("Please enter a valid number (e.g., 0.001 or -1.5).")


def main():
    print("=== Numerical Root-Finding Solver ===")
    print("1. Bisection Method  (solves f(x) = 0 on [a, b])")
    print("2. Fixed-Point Method (solves f(x) = 0 for initial x0)")

    choice = input("\nChoose a method (1 or 2): ").strip()

    expr = get_valid_expression("Enter f(x) (e.g., x**3 - x - 2): ")
    precision = get_valid_float("Enter target error/precision (e.g., 0.0001): ", positive_only=True)
    if choice == "1":
        left = get_valid_float("Enter left interval bound (a): ")
        right = get_valid_float("Enter right interval bound (b): ")

        solver = BisectionMethod(expr, precision, left, right)
        result = solver.calculate_numerical_method()

    elif choice == "2":
        x0 = get_valid_float("Enter initial guess (x0): ")

        solver = FixedPointMethod(expr, precision, x0)
        result = solver.calculate_numerical_method()

    else:
        print("Invalid selection. Please run again and choose 1 or 2.")
        return

    if result is not None:
        print(f"\nFixed point found at x = {result:.6f} in {solver.get_number_iterations()} iterations.")


if __name__ == "__main__":
    main()
