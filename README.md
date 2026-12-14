# Simulasi Numerik & LaTeX Efek Venturi (Sesuai PDF)

Direktori proyek:
`C:\Users\zaim nazhif\.gemini\antigravity\scratch\mekanika-fluida-venturi`

## Struktur Berkas

```text
mekanika-fluida-venturi/
├── python/
│   └── simulasi_venturi.py              # Skrip NumPy + Matplotlib sesuai isi PDF
├── gnuplot/
│   └── plot_venturi.gp                  # Skrip Gnuplot opsional dari data 100 titik
├── output/
│   ├── tabel_variasi_diameter.csv       # Tabel III hasil variasi diameter leher
│   ├── simulasi_venturi_100titik.dat    # Data 100 titik (linspace 0.01..0.035 m)
│   └── gambar1 & gambar2 (.png)         # Dihasilkan saat menjalankan Python/Gnuplot
└── latex/
    └── laporan_venturi.tex              # Sumber LaTeX IEEEtran lengkap sesuai PDF
```

## Cara Menjalankan

1. **Jalankan Simulasi Python (NumPy & Matplotlib):**
   ```bash
   pip install numpy matplotlib
   python python/simulasi_venturi.py
   ```
   Akan mencetak seluruh hasil Tabel II, Tabel III, konsistensi debit, bilangan Reynolds, sensitivitas, serta membuat `gambar1_kecepatan_vs_diameter.png` dan `gambar2_tekanan_vs_diameter.png` di folder `output/`.

2. **Alternatif Visualisasi Gnuplot (Opsional):**
   ```bash
   gnuplot gnuplot/plot_venturi.gp
   ```

3. **Kompilasi LaTeX:**
   Unggah `latex/laporan_venturi.tex` dan kedua gambar PNG dari `output/` ke Overleaf (atau jalankan `pdflatex laporan_venturi.tex`).
