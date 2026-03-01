# Isa Ibadov CE-1
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

def simple_gillespie(kf, kr, A0, B0, AB0, total_time):
    
    A = A0
    B = B0
    AB = AB0
    time_points = [0]
    A_values = [A]
    B_values = [B]
    AB_values = [AB]

    while time_points[-1] < total_time:
        
        r1 = kf * A * B
        r2 = kr * AB
        total_rate = r1 + r2
        dt = np.random.exponential(1 / total_rate)
        reaction = np.random.choice([1, 2], p=[r1 / total_rate, r2 / total_rate])

        if reaction == 1:
            A -= 1
            B -= 1
            AB += 1
        elif reaction == 2:
            A += 1
            B += 1
            AB -= 1

        time_points.append(time_points[-1] + dt)
        A_values.append(A)
        B_values.append(B)
        AB_values.append(AB)

    return time_points, A_values, B_values, AB_values

kf = 0.05
kr = 0.005
A0 = 800
B0 = 400
AB0 = 100
total_time = 1

time_points, A_values, B_values, AB_values = simple_gillespie(kf, kr, A0, B0, AB0, total_time)

plt.plot(time_points, A_values, label='A')
plt.plot(time_points, B_values, label='B')
plt.plot(time_points, AB_values, label='AB')
plt.xlabel('Time (s)')
plt.ylabel('Concentration')
plt.legend()
plt.show()



def calculate_theoretical_values(kf, kr, A0, B0, AB0):
    A_ss, B_ss, AB_ss = sp.symbols('A_ss B_ss AB_ss')

    equations = [
        sp.Eq(A_ss * B_ss / AB_ss, kr / kf),
        sp.Eq(A_ss + AB_ss, A0 + AB0),
        sp.Eq(B_ss + AB_ss, B0 + AB0)
    ]

    theoretical_values = sp.solve(equations, (A_ss, B_ss, AB_ss))

    return theoretical_values[0]


kf = 0.05
kr = 0.005
A0 = 800
B0 = 400
AB0 = 100

theoretical_values = calculate_theoretical_values(kf, kr, A0, B0, AB0)

print("Theoretical values at steady state:")
print(f"A_ss: {theoretical_values[0]}, B_ss: {theoretical_values[1]}, AB_ss: {theoretical_values[2]}")

def calc_steady_state_average(kf, kr, A0, B0, AB0, num_simulations=100, total_time=1):
    steady_state_results = []

    for _ in range(num_simulations):
        _, A, B, AB = simple_gillespie(kf, kr, A0, B0, AB0, total_time)
        steady_state_results.append((A[-1], B[-1], AB[-1]))

    avg_A = np.mean([result[0] for result in steady_state_results])
    avg_B = np.mean([result[1] for result in steady_state_results])
    avg_AB = np.mean([result[2] for result in steady_state_results])

    return avg_A, avg_B, avg_AB

num_simulations = 100
avg_A, avg_B, avg_AB = calc_steady_state_average(kf, kr, A0, B0, AB0, num_simulations, 1)

print(f"\nAverage Steady State Values over {num_simulations} simulations:\nA: {avg_A}\nB: {avg_B}\nAB: {avg_AB}")

def gillespie_enzymatic_reaction(k1, k_minus1, k2, E0, S0, P0, ES0, total_time):
    time_points = [0]
    E_values = [E0]
    S_values = [S0]
    P_values = [P0]
    ES_values = [ES0]

    while time_points[-1] < total_time:
        r1 = k1 * E_values[-1] * S_values[-1]
        r_minus1 = k_minus1 * ES_values[-1]
        r2 = k2 * ES_values[-1]

        total_rate = r1 + r_minus1 + r2

        if total_rate == 0:
            delta_time = np.random.exponential(scale=1)
        else:
            delta_time = np.random.exponential(scale=1/total_rate)

            reaction_choice = np.random.choice([1, 2, 3], p=[r1/total_rate, r_minus1/total_rate, r2/total_rate])

            if reaction_choice == 1:
                E_values[-1] -= 1
                S_values[-1] -= 1
                ES_values[-1] += 1
            elif reaction_choice == 2:
                E_values[-1] += 1
                S_values[-1] += 1
                ES_values[-1] -= 1
            else:
                ES_values[-1] -= 1
                E_values[-1] += 1
                P_values[-1] += 1

        time_points.append(time_points[-1] + delta_time)

        E_values.append(E_values[-1])
        S_values.append(S_values[-1])
        P_values.append(P_values[-1])
        ES_values.append(ES_values[-1])

    return time_points, E_values, S_values, P_values, ES_values

k1 = 1
k_minus1 = 0.01
k2 = 5
E0 = 10
S0 = 200
P0 = 0
ES0 = 0
total_time = 5

time_points_gillespie, E_values_gillespie, S_values_gillespie, P_values_gillespie, ES_values_gillespie = gillespie_enzymatic_reaction(
    k1, k_minus1, k2, E0, S0, P0, ES0, total_time
)

def enzymatic_reaction_deterministic(y, t, k1, k_minus1, k2):
    E, S, ES, P = y
    dEdt = -k1 * E * S + (k_minus1 + k2) * ES
    dSdt = -k1 * E * S + k_minus1 * ES
    dESdt = k1 * E * S - (k_minus1 + k2) * ES
    dPdt = k2 * ES
    return [dEdt, dSdt, dESdt, dPdt]

y0 = [E0, S0, ES0, P0]

time_points_deterministic = np.linspace(0, total_time, 1000)

solution_deterministic = odeint(enzymatic_reaction_deterministic, y0, time_points_deterministic, args=(k1, k_minus1, k2))
E_values_deterministic, S_values_deterministic, ES_values_deterministic, P_values_deterministic = solution_deterministic.T

plt.figure(figsize=(12, 8))

plt.subplot(2, 1, 1)
plt.plot(time_points_gillespie, E_values_gillespie, label='E')
plt.plot(time_points_gillespie, S_values_gillespie, label='S')
plt.plot(time_points_gillespie, ES_values_gillespie, label='ES')
plt.plot(time_points_gillespie, P_values_gillespie, label='P')
plt.title('Gillespie\'s Algorithm Simulation')
plt.xlabel('Time (s)')
plt.ylabel('Concentration')
plt.legend()

plt.subplot(2, 1, 2)
plt.plot(time_points_deterministic, E_values_deterministic, label='E')
plt.plot(time_points_deterministic, S_values_deterministic, label='S')
plt.plot(time_points_deterministic, ES_values_deterministic, label='ES')
plt.plot(time_points_deterministic, P_values_deterministic, label='P')
plt.title('Deterministic Simulation')
plt.xlabel('Time (s)')
plt.ylabel('Concentration')
plt.legend()

plt.tight_layout()
plt.show()

def calculate_relative_difference(simulation_values, deterministic_values):
    return np.abs(simulation_values - deterministic_values) / (np.abs(deterministic_values) + 1e-10)

E_values_deterministic_interpolated = np.interp(time_points_gillespie, time_points_deterministic, E_values_deterministic)
S_values_deterministic_interpolated = np.interp(time_points_gillespie, time_points_deterministic, S_values_deterministic)
ES_values_deterministic_interpolated = np.interp(time_points_gillespie, time_points_deterministic, ES_values_deterministic)
P_values_deterministic_interpolated = np.interp(time_points_gillespie, time_points_deterministic, P_values_deterministic)

#Calculate relative differences
relative_difference_E = calculate_relative_difference(E_values_gillespie, E_values_deterministic_interpolated)
relative_difference_S = calculate_relative_difference(S_values_gillespie, S_values_deterministic_interpolated)
relative_difference_ES = calculate_relative_difference(ES_values_gillespie, ES_values_deterministic_interpolated)
relative_difference_P = calculate_relative_difference(P_values_gillespie, P_values_deterministic_interpolated)

plt.figure(figsize=(12, 8))

plt.subplot(4, 1, 1)
plt.plot(time_points_gillespie, relative_difference_E, label='E')
plt.title('Relative Difference - E')
plt.xlabel('Time (s)')
plt.ylabel('Relative Difference')
plt.legend()

plt.subplot(4, 1, 2)
plt.plot(time_points_gillespie, relative_difference_S, label='S')
plt.title('Relative Difference - S')
plt.xlabel('Time (s)')
plt.ylabel('Relative Difference')
plt.legend()

plt.subplot(4, 1, 3)
plt.plot(time_points_gillespie, relative_difference_ES, label='ES')
plt.title('Relative Difference - ES')
plt.xlabel('Time (s)')
plt.ylabel('Relative Difference')
plt.legend()

plt.subplot(4, 1, 4)
plt.plot(time_points_gillespie, relative_difference_P, label='P')
plt.title('Relative Difference - P')
plt.xlabel('Time (s)')
plt.ylabel('Relative Difference')
plt.legend()

plt.tight_layout()
plt.show()