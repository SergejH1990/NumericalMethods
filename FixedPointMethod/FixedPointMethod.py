import sympy as sp
import GeneralNumericalMethods as gnm

class FixedPointMethod(gnm.NumericalFunction):
    def __init__(self, function_expression, cutoff_precision, initial_guess, max_iterations=1000):
        super().__init__(function_expression, cutoff_precision)
        self.initial_guess = initial_guess
        self.max_iterations = max_iterations

    def calculate_numerical_method(self):
        self.chosen_g = gnm.generate_fixed_point_function(self.function_expression, self.initial_guess)
        if self.chosen_g is None:
            print("Could not find a converging g(x) near the initial guess.")
            return None

        print(f"Auto-selected g(x) = {self.chosen_g}")
        g = gnm.create_function_from_string(self.chosen_g)

        self.number_iterations = 0
        x_curr = self.initial_guess

        for _ in range(self.max_iterations):
            x_next = float(g(x_curr))
            self.number_iterations += 1

            if abs(x_next) > 1e100 or x_next != x_next:
                print("Method diverged.")
                return None

            if abs(x_next - x_curr) < self.cutoff_precision:
                return x_next

            x_curr = x_next

        print("Max iterations reached.")
        return None
