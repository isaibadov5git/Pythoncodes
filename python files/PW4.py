import sympy as sp
import numpy as np
from scipy.optimize import minimize

# Symbolic solution
def symbolic_solution():
    V_a, V_b, V_c, V_d = sp.symbols('V_a V_b V_c V_d')
    V_supply = sp.symbols('V_supply')
    R1, R2, R3, R4 = sp.symbols('R1 R2 R3 R4')

    eq1 = sp.Eq(V_a, (V_supply/R1 + V_c/R3 + V_b/R3 + V_d/R4) / (1/R1 + 2/R3 + 1/R4))
    eq2 = sp.Eq(V_b, (V_supply/R2 + V_d/R3 + V_a/R3) / (1/R2 + 2/R3))
    eq3 = sp.Eq(V_c, (V_a/R3 + V_d/R3) / (1/R2 + 2/R3))
    eq4 = sp.Eq(V_d, (V_b/R3 + V_c/R3 + V_a/R4) / (1/R1 + 2/R3 + 1/R4))

    solution = sp.solve([eq1, eq2, eq3, eq4], [V_a, V_b, V_c, V_d])
    return solution

# Calculate numerical values
def numerical_solution(solution, V_supply, R1, R2, R3, R4):
    numerical_values = {sp.symbols('V_supply'): V_supply, 
                        sp.symbols('R1'): R1, 
                        sp.symbols('R2'): R2, 
                        sp.symbols('R3'): R3, 
                        sp.symbols('R4'): R4}
    
    solution_numerical = {var: expr.subs(numerical_values) for var, expr in solution.items()}
    return solution_numerical

# Linear algebra solution
def linear_algebra_solution(V_supply, R1, R2, R3, R4):
    A = np.array([[1/R1 + 2/R3 + 1/R4, -1/R3, -1/R3, -1/R4],
                  [-1/R3, 1/R2 + 2/R3, -1/R3, 0],
                  [-1/R3, -1/R3, 2/R3, -1/R3],
                  [-1/R4, 0, -1/R3, 1/R1 + 2/R3 + 1/R4]])
    
    B = np.array([V_supply/R1, V_supply/R2, 0, 0])
    return np.linalg.solve(A, B)

# Cost function for optimization
def cost_function(variables, V_supply, R1, R2, R3, R4):
    V_a, V_b, V_c, V_d = variables
    eq1 = (V_supply / R1 + V_c / R3 + V_b / R3 + V_d / R4) / (1/R1 + 2/R3 + 1/R4) - V_a
    eq2 = (V_supply / R2 + V_d / R3 + V_a / R3) / (1/R2 + 2/R3) - V_b
    eq3 = (V_a / R3 + V_d / R3) / (1/R2 + 2/R3) - V_c
    eq4 = (V_b / R3 + V_c / R3 + V_a / R4) / (1/R1 + 2/R3 + 1/R4) - V_d
    return eq1**2 + eq2**2 + eq3**2 + eq4**2

# Optimization using scipy
def optimize_solution(V_supply, R1, R2, R3, R4):
    initial_guess = [0, 0, 0, 0]
    result = minimize(cost_function, initial_guess, args=(V_supply, R1, R2, R3, R4))
    return result.x

# Main execution
V_supply = 15
R1 = 1000
R2 = 2000
R3 = 10000
R4 = 500

# Get symbolic and numerical solutions
solution = symbolic_solution()
solution_numerical = numerical_solution(solution, V_supply, R1, R2, R3, R4)

print("Symbolic Solution:")
for var, expr in solution.items():
    print(f"{var} = {sp.simplify(expr)}")

print("\nNumerical Solution:")
for var, value in solution_numerical.items():
    print(f"{var} = {value.evalf()} V")

# Linear algebra solution
linear_solution = linear_algebra_solution(V_supply, R1, R2, R3, R4)
print("\nLinear Algebra Solution:")
for i, value in enumerate(linear_solution):
    print(f"V_{chr(97 + i)} = {value:.3f} V")  # V_a, V_b, V_c, V_d

# Optimization solution
optimized_solution = optimize_solution(V_supply, R1, R2, R3, R4)
print("\nOptimization Solution:")
for i, value in enumerate(optimized_solution):
    print(f"V_{chr(97 + i)} = {value:.3f} V")  # V_a, V_b, V_c, V_d
