import GeneralNumericalMethods as gnm

class BisectionMethod(gnm.NumericalFunction):
    def __init__(self, function_expression, cutoff_precision, left, right):
        super().__init__(function_expression, cutoff_precision)
        self.left = left
        self.right = right
    
    def calculate_numerical_method(self):
        user_function = gnm.create_function_from_string(self.function_expression)

        # Check if root between starting point exist.
        if user_function(self.left) * user_function(self.right) >= 0:
            print("No root could be detected from the intervall")
            return None

        # initialize variables
        self.number_iterations = 0
        mid = self.left

        # Try to find root between the two starting points while error is bigger than the desired precision.
        while (self.right - self.left) / 2.0  > self.cutoff_precision:
            mid = (self.left + self.right) / 2
            self.number_iterations += 1
            function_mid = user_function(mid)

            if function_mid == 0:
                break
            if user_function(self.left) * function_mid < 0:
                self.right = mid
            elif function_mid * user_function(self.right) < 0:
                self.left = mid
        
        return mid

def main():
    functionExpression = "x**3 - 1 + tan(x)"
    bisection = BisectionMethod(functionExpression, 0.001, -1, 2)
    foundRoot = bisection.calculate_numerical_method()

    if foundRoot != None:
        print(f"The root of {functionExpression}  is at x = {foundRoot:.5f}. It took {bisection.number_iterations} iterations to find.")

if __name__ == '__main__':
    main()
