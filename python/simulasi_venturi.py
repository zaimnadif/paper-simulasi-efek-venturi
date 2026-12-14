#!/usr/bin/env python3
"""
Analisis Teoretis dan Simulasi Numerik Efek Venturi pada Aliran Fluida Menggunakan Python
Sesuai dengan parameter, persamaan, tabel, dan grafik pada laporan PDF.

Kebutuhan pustaka:
    pip install numpy matplotlib
"""

from __future__ import annotations

import csv
import math
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


def luas_lingkaran(diameter: np.ndarray | float) -> np.ndarray | float:
    """Menghitung luas penampang lingkaran A = pi * D^2 / 4."""
    return math.pi * (diameter ** 2) / 4.0


def ketidakpastian_relatif_kecepatan(u_Q: float, Q: float, u_D: float, D: float) -> float:
    """
    Menghitung ketidakpastian relatif kecepatan (Persamaan 44):
        u_v / v = sqrt((u_Q / Q)^2 + (2 * u_D / D)^2)
    """
    return math.sqrt((u_Q / Q) ** 2 + (2.0 * u_D / D) ** 2)


def kesalahan_relatif_persen(x_eksperimen: float, x_teori: float) -> float:
    """
    Menghitung persentase kesalahan relatif (Persamaan 45):
        E_r = |X_eksperimen - X_teori| / |X_eksperimen| * 100%
    """
    return abs(x_eksperimen - x_teori) / abs(x_eksperimen) * 100.0


def main() -> None:
    root_dir = Path(__file__).resolve().parent.parent
    out_dir = root_dir / "output"
    out_dir.mkdir(parents=True, exist_ok=True)

    # 1. Parameter Simulasi (Tabel I)
    rho = 1000.0       # Massa jenis air (kg/m^3)
    D1 = 0.04          # Diameter inlet (m)
    D2_nom = 0.02      # Diameter leher nominal (m)
    Q = 0.0005         # Debit aliran konstan (m^3/s)
    mu = 1.0e-3        # Viskositas dinamis air pada suhu ruang (Pa.s)

    # 2. Perhitungan Teoretis Utama (D1 = 0,04 m, D2 = 0,02 m) - Tabel II
    A1 = float(luas_lingkaran(D1))
    A2 = float(luas_lingkaran(D2_nom))
    v1 = Q / A1
    v2 = Q / A2
    delta_P = 0.5 * rho * (v2 ** 2 - v1 ** 2)

    # Pemeriksaan konsistensi debit (Persamaan 23-26)
    Q1_cek = A1 * v1
    Q2_cek = A2 * v2

    # Analisis sensitivitas pada D2 = 0,02 m (Persamaan 33 & 35)
    dv2_dD2 = -(8.0 * Q) / (math.pi * (D2_nom ** 3))
    ddP_dD2 = -(32.0 * rho * (Q ** 2)) / ((math.pi ** 2) * (D2_nom ** 5))

    # Bilangan Reynolds (Persamaan 36-40)
    Re1 = (rho * v1 * D1) / mu
    Re2 = (rho * v2 * D2_nom) / mu

    print("=== HASIL PERHITUNGAN TEORETIS (TABEL II) ===")
    print(f"Diameter inlet (D1)   : {D1:.2f} m")
    print(f"Diameter leher (D2)   : {D2_nom:.2f} m")
    print(f"Luas inlet (A1)       : {A1:.6f} m^2 ({A1:.4e} m^2)")
    print(f"Luas leher (A2)       : {A2:.6f} m^2 ({A2:.4e} m^2)")
    print(f"Kecepatan inlet (v1)  : {v1:.4f} m/s ({v1:.10f})")
    print(f"Kecepatan leher (v2)  : {v2:.4f} m/s ({v2:.10f})")
    print(f"Perbedaan tekanan (dP): {delta_P:.2f} Pa")
    print(f"Konsistensi debit     : Q1 = {Q1_cek:.4f} m^3/s, Q2 = {Q2_cek:.4f} m^3/s")
    print(f"Bilangan Reynolds     : Re1 = {Re1:.0f}, Re2 = {Re2:.0f}")
    print(f"Sensitivitas (D2=0.02): dv2/dD2 = {dv2_dD2:.2f} (m/s)/m, d(dP)/dD2 = {ddP_dD2:.2f} Pa/m")

    # 3. Tabel Variasi Diameter Leher (Tabel III)
    D2_tabel = np.array([0.010, 0.015, 0.020, 0.025, 0.030, 0.035])
    A2_tabel = luas_lingkaran(D2_tabel)
    v2_tabel = Q / A2_tabel
    dP_tabel = 0.5 * rho * (v2_tabel ** 2 - v1 ** 2)

    print("\n=== HASIL VARIASI DIAMETER LEHER (TABEL III) ===")
    print("Diameter (m) | Kecepatan (m/s) | Delta P (Pa)")
    with (out_dir / "tabel_variasi_diameter.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["diameter_m", "luas_m2", "kecepatan_m_s", "delta_P_Pa"])
        for d, a, v, dp in zip(D2_tabel, A2_tabel, v2_tabel, dP_tabel):
            print(f"{d:12.3f} | {v:15.4f} | {dp:12.2f}")
            writer.writerow([f"{d:.3f}", f"{a:.6e}", f"{v:.4f}", f"{dp:.2f}"])

    # 4. Simulasi Numerik 100 Titik (linspace 0,01 m hingga 0,035 m)
    D2_sim = np.linspace(0.01, 0.035, 100)
    A2_sim = luas_lingkaran(D2_sim)
    v2_sim = Q / A2_sim
    dP_sim = 0.5 * rho * (v2_sim ** 2 - v1 ** 2)

    with (out_dir / "simulasi_venturi_100titik.dat").open("w", encoding="utf-8") as f:
        f.write("# D2_m v2_m_s delta_P_Pa\n")
        for d, v, dp in zip(D2_sim, v2_sim, dP_sim):
            f.write(f"{d:.6f} {v:.6f} {dp:.4f}\n")

    # 5. Visualisasi Grafik Menggunakan Matplotlib (Gambar 1 dan Gambar 2)
    plt.rcParams["font.family"] = "serif"

    # Gambar 1: Hubungan diameter leher pipa terhadap kecepatan fluida
    fig1, ax1 = plt.subplots(figsize=(6.4, 4.2), dpi=300)
    ax1.plot(D2_sim, v2_sim, color="#1f77b4", linewidth=1.6)
    ax1.set_title("Hubungan Diameter Leher Pipa terhadap Kecepatan", fontsize=11)
    ax1.set_xlabel("Diameter Leher Pipa (m)", fontsize=10)
    ax1.set_ylabel("Kecepatan Fluida (m/s)", fontsize=10)
    ax1.grid(True, linestyle="-", linewidth=0.5, alpha=0.7)
    fig1.tight_layout()
    fig1.savefig(out_dir / "gambar1_kecepatan_vs_diameter.png")
    plt.close(fig1)

    # Gambar 2: Hubungan diameter leher pipa terhadap perbedaan tekanan
    fig2, ax2 = plt.subplots(figsize=(6.4, 4.2), dpi=300)
    ax2.plot(D2_sim, dP_sim, color="#1f77b4", linewidth=1.6)
    ax2.set_title("Hubungan Diameter Leher Pipa terhadap Tekanan", fontsize=11)
    ax2.set_xlabel("Diameter Leher Pipa (m)", fontsize=10)
    ax2.set_ylabel("Perbedaan Tekanan (Pa)", fontsize=10)
    ax2.grid(True, linestyle="-", linewidth=0.5, alpha=0.7)
    fig2.tight_layout()
    fig2.savefig(out_dir / "gambar2_tekanan_vs_diameter.png")
    plt.close(fig2)

    print(f"\nGrafik dan tabel hasil simulasi tersimpan di: {out_dir}")


if __name__ == "__main__":
    main()
