import sympy as sp
import GeneralNumericalMethods as gnm

class FixedPointMethod(gnm.NumericalFunction):
    def __init__(self, function_expression, cutoff_precision, initial_guess, max_iterations=1000):
        super().__init__(function_expression, cutoff_precision)
        self.initial_guess = initial_guess
        self.max_iterations = max_iterations

    def calculate_numerical_method(self):
        x = sp.Symbol('x')
        expr = sp.sympify(self.function_expression)
        g = sp.lambdify(x, expr, modules=['numpy'])
        g_prime = sp.lambdify(x, sp.diff(expr, x), modules=['numpy'])

        if abs(g_prime(self.initial_guess)) >= 1:
            print(f"Warning: |g'({self.initial_guess})| >= 1. Method may diverge.")

        self.number_iterations = 0
        x_curr = self.initial_guess

        for _ in range(self.max_iterations):
            x_next = g(x_curr)
            self.number_iterations += 1

            # Catch overflow / divergence early
            if abs(x_next) > 1e100 or x_next != x_next:  # x_next != x_next checks for NaN
                print("Method diverged.")
                return None

            if abs(x_next - x_curr) < self.cutoff_precision:
                return x_next

            x_curr = x_next

        print("Max iterations reached without converging.")
        return None

def main():
    functionExpression = "sqrt(x + 2)"
    fixed_point = FixedPointMethod(functionExpression, 0.01, -1)
    foundRoot = fixed_point.calculate_numerical_method()

    if foundRoot != None:
        print(f"The root of {functionExpression}  is at x = {foundRoot:.5f}. It took {fixed_point.number_iterations} iterations to find.")

if __name__ == '__main__':
    main()
