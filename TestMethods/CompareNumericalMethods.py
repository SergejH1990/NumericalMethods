import time
import NumericalMethods.GeneralNumericalMethods as gnm
from NumericalMethods.BisectionMethod import BisectionMethod
from NumericalMethods.FixedPointMethod import FixedPointMethod


class MethodComparator:
    def __init__(self, function_expression, cutoff_precision):
        self.function_expression = function_expression
        self.cutoff_precision = cutoff_precision
        self.f = gnm.create_function_from_string(function_expression)
        self.methods = []  # Stores tuples of (name, solver_instance)
        self.results = []

    def add_method(self, name, solver_class, *extra_args, **extra_kwargs):
        """
        Instantiates any NumericalFunction subclass by automatically passing
        the shared (function_expression, cutoff_precision) first, followed by
        method-specific parameters like (left, right) or (initial_guess).
        """
        solver = solver_class(
            self.function_expression,
            self.cutoff_precision,
            *extra_args,
            **extra_kwargs
        )
        self.methods.append((name, solver))
        return self  # Allows method chaining

    def run_all(self):
        self.results.clear()

        for name, solver in self.methods:
            start_time = time.perf_counter()
            root = solver.calculate_numerical_method()
            elapsed_ms = (time.perf_counter() - start_time) * 1000

            if root is not None:
                residual_error = abs(float(self.f(root)))
                status = "Converged"
            else:
                residual_error = None
                status = "Failed"

            self.results.append({
                "name": name,
                "status": status,
                "root": root,
                "residual_error": residual_error,
                "iterations": solver.get_number_iterations(),
                "time_ms": elapsed_ms,
            })

        return self.results

    def print_report(self):
        if not self.results:
            self.run_all()

        print(f"\n=== Benchmark: f(x) = {self.function_expression} | Target Precision: {self.cutoff_precision} ===")
        header = f"{'Method':<16} | {'Status':<10} | {'Root (x)':<14} | {'|f(x)| Error':<13} | {'Iters':<6} | {'Time (ms)':<9}"
        print("-" * len(header))
        print(header)
        print("-" * len(header))

        for res in self.results:
            if res["root"] is not None:
                print(
                    f"{res['name']:<16} | {res['status']:<10} | "
                    f"{res['root']:<14.8f} | {res['residual_error']:<13.2e} | "
                    f"{res['iterations']:<6} | {res['time_ms']:<9.3f}"
                )
            else:
                print(
                    f"{res['name']:<16} | {res['status']:<10} | "
                    f"{'N/A':<14} | {'N/A':<13} | "
                    f"{res['iterations']:<6} | {res['time_ms']:<9.3f}"
                )


if __name__ == "__main__":
    # Example 1: cos(x) = 0 (True root: pi/2 ≈ 1.57079633)
    comp1 = MethodComparator("cos(x)", cutoff_precision=1e-6)
    comp1.add_method("Bisection", BisectionMethod, 0.0, 3.0)
    comp1.add_method("Fixed-Point", FixedPointMethod, 0.5)
    comp1.print_report()

    # Example 2: x^3 - x - 2 = 0 (True root ≈ 1.52137971)
    comp2 = MethodComparator("x**3 - x - 2", cutoff_precision=1e-6)
    comp2.add_method("Bisection", BisectionMethod, 1.0, 2.0)
    comp2.add_method("Fixed-Point", FixedPointMethod, 1.5)
    comp2.print_report()
