
import numpy as np
from scipy.integrate import solve_ivp


def run_simulation(
    J=1e-4,
    tau_m=0.542705624,
    kQ=1.266913754e-6,
    t_end=1.0,
    n_points=1001
):
    # Validasi parameter
    if J <= 0 or tau_m <= 0 or kQ < 0:
        raise ValueError("Parameter simulasi tidak valid.")

    if t_end <= 0 or n_points < 2:
        raise ValueError("Durasi harus positif dan titik minimal 2.")

    # Persamaan dinamika rotasi BLDC
    def dynamics(t, state):
        omega = state[0]
        alpha = (tau_m - kQ * omega**2) / J
        return [alpha]

    # Rentang waktu
    t = np.linspace(0, t_end, n_points)

    # Penyelesaian numerik
    sol = solve_ivp(
        dynamics,
        [0, t_end],
        [0],
        t_eval=t,
        method="RK45",
        rtol=1e-9,
        atol=1e-11
    )

    if not sol.success:
        raise RuntimeError(sol.message)

    # Hasil simulasi
    omega = sol.y[0]
    alpha = (tau_m - kQ * omega**2) / J
    rpm = omega * 60 / (2 * np.pi)
    torque_drag = kQ * omega**2

    # Kecepatan tunak teoritis
    omega_steady = np.sqrt(tau_m / kQ) if kQ > 0 else None
    rpm_steady = (
        omega_steady * 60 / (2 * np.pi)
        if omega_steady is not None else None
    )

    t95 = (
        J / np.sqrt(tau_m * kQ) * np.arctanh(0.95)
        if kQ > 0 else None
    )

    return {
        "time": t,
        "omega": omega,
        "rpm": rpm,
        "alpha": alpha,
        "torque_drag": torque_drag,
        "omega_steady": omega_steady,
        "rpm_steady": rpm_steady,
        "t95": t95
    }


if __name__ == "__main__":
    result = run_simulation()

    print("=== SIMULASI DINAMIKA BLDC ===")
    print(f"RPM akhir          : {result['rpm'][-1]:.2f}")
    print(f"RPM tunak teoritis : {result['rpm_steady']:.2f}")
    print(f"Waktu t95          : {result['t95']:.4f} s")
