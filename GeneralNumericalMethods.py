import sympy as sp
from abc import ABC, abstractmethod

def create_function_from_string(expression):
    x = sp.Symbol("x")
    equation = sp.sympify(expression)
    return sp.lambdify(x, equation, modules=['numpy'])

def generate_fixed_point_function(f_expr_str, x0):
    x, y = sp.symbols('x y')
    function_expression = sp.sympify(f_expr_str)
    candidates = []

    # Try algebraic rearrangements by isolating each occurrence of 'x'
    def replace_one_x(expr):
        if expr == x:
            return [y]
        if not expr.args:
            return []
        results = []
        for i, arg in enumerate(expr.args):
            for sub in replace_one_x(arg):
                new_args = list(expr.args)
                new_args[i] = sub
                results.append(expr.func(*new_args))
        return results

    modified_functions = replace_one_x(function_expression)
    for function in modified_functions:
        try:
            solutions = sp.solve(function, y)
            candidates.extend(solutions)
        except Exception:
            pass

    # Always include damped fallback: g(x) = x - f(x) / f'(x0)
    derivative_expression = sp.diff(function_expression, x)
    try:
        slope_at_x0 = complex(derivative_expression.subs(x, x0))
        if abs(slope_at_x0.imag) < 1e-12:
            scale = 1.0 / max(abs(slope_at_x0.real), 1.0)
            direction = -1.0 if slope_at_x0.real < 0 else 1.0

            for factor in [1.0, 0.5, 0.25, 0.1, 0.05]:
                alpha = direction * scale * factor
                candidates.append(x - alpha * function_expression)
    except (TypeError, ValueError, ZeroDivisionError):
        pass

    # Score candidates by |g'(x0)| < 1 (smaller = faster convergence)
    best_fix_point_function = None
    best_score = (1.0, float('inf'))

    for candidate in set(candidates):
        if not candidate.has(x):
            continue

        try:
            candidate_derivative = sp.diff(candidate, x)
            candidate_value = complex(candidate.subs(x, x0))
            candidate_derivative_value = complex(candidate_derivative.subs(x, x0))

            if abs(candidate_value.imag) > 1e-12 or abs(candidate_derivative_value.imag) > 1e-12:
                continue

            slope_x1 = complex(candidate_derivative.subs(x, candidate_value.real))
            if abs(slope_x1.imag) > 1e-12:
                continue

            s0 = abs(candidate_derivative_value.real)
            s1 = abs(slope_x1.real)
            step_distance = abs(candidate_value.real - x0)

            if s0 < 1.0 and s1 < 1.0 and (s1, step_distance) < best_score:
                best_score = (s1, step_distance)
                best_fix_point_function = candidate
        except Exception:
            continue

    return str(best_fix_point_function) if best_fix_point_function is not None else None

class NumericalFunction(ABC):
    def __init__(self, function_expression, cutoff_precision):
        self.function_expression = function_expression
        self.cutoff_precision = cutoff_precision
        self.number_iterations = 0

    def set_cutoff(self, cutoff):
        self.cutoff_precision = cutoff

    def set_function_expression(self, function_expression):
        self.function_expression = function_expression
    
    def get_number_iterations(self):
        return self.number_iterations

    @abstractmethod
    def calculate_numerical_method(self):
        pass


