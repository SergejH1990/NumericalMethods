import sys
from pathlib import Path
import sympy as sp
from PySide6.QtCore import QObject, Slot, Signal, Property
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine

from NumericalMethods.BisectionMethod import BisectionMethod
from NumericalMethods.FixedPointMethod import FixedPointMethod


class SolverBackend(QObject):
    resultChanged = Signal()

    def __init__(self):
        super().__init__()
        self._result = "Results will appear here..."

    @Property(str, notify=resultChanged)
    def result(self):
        return self._result

    def _set_result(self, text):
        self._result = text
        self.resultChanged.emit()

    @Slot(str, str, float, float, float)
    def solve(self, method, func_str, precision, param1, param2):
        try:
            x = sp.Symbol('x')
            expr = sp.sympify(func_str.strip())
            if not expr.free_symbols.issubset({x}):
                self._set_result("Input Error: Only variable 'x' is allowed.")
                return
            if precision <= 0:
                self._set_result("Input Error: Target precision must be greater than 0.")
                return
            if param1 != param1 or (method == "Bisection" and param2 != param2):
                self._set_result("Input Error: Starting values must be valid numbers.")
                return
        except Exception as e:
            self._set_result(f"Input Error: Invalid math expression or parameter ({e})")
            return

        try:
            if method == "Bisection":
                solver = BisectionMethod(func_str, precision, param1, param2)
            else:
                solver = FixedPointMethod(func_str, precision, param1)

            root = solver.calculate_numerical_method()

            if root is not None:
                msg = (
                    f"Method: {method}\n"
                    f"Root: x = {float(root):.8f}\n"
                    f"Iterations: {solver.get_number_iterations()}"
                )
                if getattr(solver, "chosen_g", None):
                    msg += f"\nAuto-selected g(x) = {solver.chosen_g}"
                self._set_result(msg)
            else:
                 self._set_result(f"{method} failed to converge with the given parameters.")
        except Exception as e:
            print("SOLVER ERROR:", repr(e))
            self._set_result(f"Solver Error: {e}")

if __name__ == "__main__":
    app = QGuiApplication(sys.argv)
    engine = QQmlApplicationEngine()

    backend = SolverBackend()
    engine.rootContext().setContextProperty("backend", backend)

    qml_file = Path(__file__).resolve().parent / "main.qml"
    engine.load(qml_file)

    if not engine.rootObjects():
        sys.exit(-1)
    sys.exit(app.exec())
