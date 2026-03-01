import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt

# 1. RC Circuit Solution
def rc_bridge(y, t, R, C, Vin):
    return (Vin - y) / (R * C)

def solve_rc_bridge(R=1000, C=1e-9, Vin=5, t_end=10e-6, num_points=1000):
    t = np.linspace(0, t_end, num_points)
    Vc_num = odeint(rc_bridge, 0, t, args=(R, C, Vin)).flatten()
    Vc_ana = Vin * (1 - np.exp(-t / (R * C)))

    plt.figure(figsize=(10, 4))
    plt.subplot(1, 2, 1)
    plt.plot(t * 1e6, Vc_num, label='Numerical')
    plt.plot(t * 1e6, Vc_ana, '--', label='Analytic')
    plt.xlabel('Time (μs)')
    plt.ylabel('Voltage (V)')
    plt.legend()
    plt.grid(True)

    plt.subplot(1, 2, 2)
    error = np.abs((Vc_num - Vc_ana) / Vc_ana) * 100
    plt.plot(t * 1e6, error)
    plt.xlabel('Time (μs)')
    plt.ylabel('Error (%)')
    plt.grid(True)

    plt.tight_layout()
    plt.show()

# 2. Simple Pendulum Solution
def simple_pendulum(state, t, L):
    theta, omega = state
    return [omega, -(9.81 / L) * np.sin(theta)]

def solve_simple_pendulum(L=0.2, t_end=5, num_points=1000):
    t = np.linspace(0, t_end, num_points)
    angles = [np.radians(5), np.radians(45)]
    results = [odeint(simple_pendulum, [angle, 0], t, args=(L,))[:, 0] for angle in angles]

    plt.figure(figsize=(10, 4))
    for i, result in enumerate(results):
        plt.subplot(1, 2, i + 1)
        plt.plot(t, np.degrees(result), label=f'Initial Angle = {np.degrees(angles[i])}°')
        plt.xlabel('Time (s)')
        plt.ylabel('Angle (degrees)')
        plt.grid(True)
    plt.tight_layout()
    plt.show()

# 3. Double Pendulum Solution
def double_pendulum(state, t, L):
    theta1, omega1, theta2, omega2 = state
    delta = theta1 - theta2
    denom = 2 - np.cos(delta)**2
    return [
        omega1,
        (-9.81 * np.sin(theta1) + np.cos(delta) * 9.81 * np.sin(theta2)) / denom,
        omega2,
        (-9.81 * np.sin(theta2) + np.cos(delta) * 9.81 * np.sin(theta1)) / denom,
    ]

def solve_double_pendulum(L=1.0, t_end=10, num_points=1000):
    t = np.linspace(0, t_end, num_points)
    states = [[np.radians(45), 0, np.radians(-45), 0], [np.radians(30), 0, 0, 0]]

    plt.figure(figsize=(10, 6))
    for i, state0 in enumerate(states):
        sol = odeint(double_pendulum, state0, t, args=(L,))
        x1, y1 = L * np.sin(sol[:, 0]), -L * np.cos(sol[:, 0])
        x2, y2 = x1 + L * np.sin(sol[:, 2]), y1 - L * np.cos(sol[:, 2])

        plt.subplot(1, 2, i + 1)
        plt.plot(x2, y2)
        plt.title(f'Case {i + 1}')
        plt.axis('equal')
        plt.grid(True)

    plt.tight_layout()
    plt.show()

# Main function to call all solutions
def main():
    solve_rc_bridge()
    solve_simple_pendulum()
    solve_double_pendulum()

main()
