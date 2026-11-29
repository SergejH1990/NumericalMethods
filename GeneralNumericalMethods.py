import sympy as sp
from abc import ABC, abstractmethod

def create_function_from_string(expression):
    x = sp.Symbol("x")
    equation = sp.sympify(expression)
    return sp.lambdify(x, equation, modules=['numpy'])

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


