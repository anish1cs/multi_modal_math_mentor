import sympy as sp

def solve_expression(expr):
    x = sp.symbols("x")
    try:
        return str(sp.solve(sp.sympify(expr), x))
    except Exception as e:
        return f"Error: {e}"
