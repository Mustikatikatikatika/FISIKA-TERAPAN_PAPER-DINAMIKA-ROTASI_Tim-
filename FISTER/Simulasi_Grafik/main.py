
import os
import numpy as np

from simulation import run_simulation


# =====================================
# DIREKTORI PROYEK
# =====================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)


# =====================================
# FUNGSI MENYIMPAN CSV
# =====================================

def save_csv(filename, columns, data):

    path = os.path.join(DATA_DIR, filename)

    np.savetxt(
        path,
        np.column_stack(data),
        delimiter=",",
        header=",".join(columns),
        comments=""
    )

    return path


# =====================================
# SOLUSI ANALITIK
# =====================================

def analytical_solution(t, J, tau_m, kQ):

    if kQ > 0:

        omega = np.sqrt(tau_m / kQ) * np.tanh(
            np.sqrt(tau_m * kQ) / J * t
        )

    else:

        omega = (tau_m / J) * t

    return omega


# =====================================
# GENERATE SELURUH DATA SIMULASI
# =====================================

def generate_data(
    J=1e-4,
    tau_m=0.542705624,
    kQ=1.266913754e-6,
    t_end=1.0,
    n_points=1001
):

    if J <= 0 or tau_m <= 0 or kQ < 0 or t_end <= 0:
        raise ValueError("Parameter simulasi tidak valid.")

    if n_points < 2:
        raise ValueError("Jumlah titik minimal 2.")

    # SIMULASI NOMINAL

    result = run_simulation(
        J=J,
        tau_m=tau_m,
        kQ=kQ,
        t_end=t_end,
        n_points=n_points
    )

    omega_analytical = analytical_solution(
        result["time"],
        J,
        tau_m,
        kQ
    )

    save_csv(
        "nominal.csv",
        [
            "time",
            "omega_numeric",
            "omega_analytical",
            "rpm",
            "alpha"
        ],
        [
            result["time"],
            result["omega"],
            omega_analytical,
            result["rpm"],
            result["alpha"]
        ]
    )

    # VARIASI MOMEN INERSIA

    for factor in [0.5, 1.0, 1.5]:

        r = run_simulation(
            J=J * factor,
            tau_m=tau_m,
            kQ=kQ,
            t_end=t_end,
            n_points=n_points
        )

        save_csv(
            f"inertia_{factor}.csv",
            ["time", "omega"],
            [r["time"], r["omega"]]
        )

    # VARIASI KOEFISIEN HAMBAT

    for factor in [0.5, 1.0, 1.5]:

        r = run_simulation(
            J=J,
            tau_m=tau_m,
            kQ=kQ * factor,
            t_end=t_end,
            n_points=n_points
        )

        save_csv(
            f"drag_{factor}.csv",
            ["time", "omega"],
            [r["time"], r["omega"]]
        )

    print("===================================")
    print("DATA SIMULASI BERHASIL DIPERBARUI")
    print("===================================")
    print(f"Momen inersia       : {J:.6g} kg m2")
    print(f"Torsi motor         : {tau_m:.6f} Nm")
    print(f"Koefisien hambat    : {kQ:.6e} Nm s2")
    print(f"Durasi simulasi     : {t_end:.2f} s")
    print(f"RPM akhir           : {result['rpm'][-1]:.2f}")

    print("File CSV tersimpan di:", DATA_DIR)

    return result


# =====================================
# PROGRAM UTAMA
# =====================================

if __name__ == "__main__":

    generate_data()

    print("Data siap divisualisasikan dengan GNUplot.")
